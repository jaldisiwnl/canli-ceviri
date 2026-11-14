"""KART v2 D4 - Stage K (quality; independent of machine load; 1 repeat + determinism check).

ASR WER on the full ASR sets: A0 (GPU, offline); A1 and A2 x 160/560/1120 ms on GPU;
A1 on CPU at 560 and 1120 ms (CPU gives numerically different results, G18).
Endpointing threshold 800 ms (as in the app). No latency pass here.
MT chrF++ on the 900-row race set (never the tuning slice): M1q8, M1q4, M2, M3, M4;
context 4096, greedy decoding; M3 uses the format chosen by tune_m3.py.
Determinism: one ASR config and one MT model are run twice on the small samples;
WER / chrF++ must not differ.

Resumable (D8): rerunning the same command skips finished configurations.
Writes out/stageK/<tag>/... and docs/faz1/sonuc-K-<tag>.md.

Usage (full):  python bench/run_stage_k.py --tag K
Usage (small): python bench/run_stage_k.py --tag Ksmall --asr-manifest testdata/small/asr_manifest.jsonl \
                   --mt-manifest testdata/small/mt_race20.jsonl
"""
from __future__ import annotations

import argparse
import json
import sys
import time

from common import OUT, ROOT, ensure_all_manifest, utf8_stdout, write_text
from stage_common import Result, run_config

ASR_CONFIGS: list[tuple[str, str, int]] = (
    [("A0", "gpu", 0)] + [(m, "gpu", c) for m in ("A1", "A2") for c in (160, 560, 1120)]
    + [("A1", "cpu", 560), ("A1", "cpu", 1120)])
MT_MODELS = ["M1q8", "M1q4", "M2", "M3", "M4"]
PUBLISHED_AMI = {("A0", 0): 11.39, ("A1", 1120): 11.73}  # model cards (ARASTIRMA-adaylar.md section 1)
TOLERANCE = 2.0  # KART: +-2 points vs published
DET_ASR = ("A1", "gpu", 160)
DET_MT = "M1q4"


def asr_cmd(model: str, dev: str, chunk: int, manifest: str, tag: str, name: str) -> list[str]:
    cmd = [str(ROOT / "bench" / "asr_bench.py"), "--model", model, "--device", dev, "--manifest", manifest,
           "--latency-n", "0", "--tag", tag, "--name", name, "--eou-ms", "800"]
    return cmd + (["--chunk-ms", str(chunk)] if chunk else [])


def mt_cmd(model: str, manifest: str, tag: str, name: str) -> list[str]:
    return [str(ROOT / "bench" / "mt_bench.py"), "--model", model, "--manifest", manifest, "--tag", tag,
            "--name", name, "--ctx", "4096"]


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="K")
    ap.add_argument("--asr-manifest", default="testdata/asr/all_manifest.jsonl")
    ap.add_argument("--mt-manifest", default="testdata/mt/race900.jsonl")
    ap.add_argument("--only", choices=["asr", "mt", "all"], default="all")
    args = ap.parse_args()
    if args.mt_manifest.replace("\\", "/") == "testdata/mt/tune60.jsonl":
        raise SystemExit("the tuning slice never enters a race score (KART v2 D2)")
    ensure_all_manifest()
    stage_dir = OUT / "stageK" / args.tag
    tag = f"../stageK/{args.tag}"  # asr_bench/mt_bench write OUT/<kind>/<tag>/<name>
    t0 = time.perf_counter()
    asr_res: dict[str, Result] = {}
    mt_res: dict[str, Result] = {}
    if args.only in ("asr", "all"):
        for model, dev, chunk in ASR_CONFIGS:
            name = f"{model}-{dev}-{chunk}ms-eou800" if chunk else f"{model}-{dev}-offline"
            params = {"kind": "asr-wer", "model": model, "device": dev, "chunk_ms": chunk, "eou_ms": 800,
                      "manifest": args.asr_manifest}
            asr_res[name] = run_config(stage_dir, f"asr/{name}", asr_cmd(model, dev, chunk, args.asr_manifest, tag + "/asr", name),
                                       stage_dir / "asr" / name / "summary.json", params)
    if args.only in ("mt", "all"):
        for m in MT_MODELS:
            params = {"kind": "mt-chrf", "model": m, "ctx": 4096, "manifest": args.mt_manifest}
            mt_res[m] = run_config(stage_dir, f"mt/{m}", mt_cmd(m, args.mt_manifest, tag + "/mt", m),
                                   stage_dir / "mt" / m / "summary.json", params)
    # determinism (small samples, two runs each)
    det_lines: list[str] = []
    if args.only in ("asr", "all"):
        m, d, c = DET_ASR
        for k in ("a", "b"):
            n = f"det-{m}-{d}-{c}ms-{k}"
            run_config(stage_dir, f"asr/{n}", asr_cmd(m, d, c, "testdata/small/asr_manifest.jsonl", tag + "/asr", n),
                       stage_dir / "asr" / n / "summary.json",
                       {"kind": "det-asr", "run": k, "manifest": "testdata/small/asr_manifest.jsonl"})
        det_lines.append(compare(stage_dir / "asr" / f"det-{m}-{d}-{c}ms-a", stage_dir / "asr" / f"det-{m}-{d}-{c}ms-b"))
    if args.only in ("mt", "all"):
        for k in ("a", "b"):
            n = f"det-{DET_MT}-{k}"
            run_config(stage_dir, f"mt/{n}", mt_cmd(DET_MT, "testdata/small/mt_race20.jsonl", tag + "/mt", n),
                       stage_dir / "mt" / n / "summary.json",
                       {"kind": "det-mt", "run": k, "manifest": "testdata/small/mt_race20.jsonl"})
        det_lines.append(compare(stage_dir / "mt" / f"det-{DET_MT}-a", stage_dir / "mt" / f"det-{DET_MT}-b"))
    write_report(args, asr_res, mt_res, det_lines, time.perf_counter() - t0)
    return 0


def compare(a: object, b: object) -> str:
    import subprocess  # noqa: PLC0415

    p = subprocess.run([sys.executable, str(ROOT / "bench" / "compare_runs.py"), str(a), str(b)],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
    lines = p.stdout.decode("utf-8", errors="replace").strip().splitlines()
    return f"{a} vs {b}: " + (" | ".join(lines[-2:]) if lines else "no output")


def write_report(args: argparse.Namespace, asr: dict[str, Result], mt: dict[str, Result], det: list[str], secs: float) -> None:
    md = [f"# Sonuç — Aşama K (kalite), {args.tag}", "", "`bench/run_stage_k.py` yazar; elle düzenlenmez.", "",
          f"- yazıya dökme kümesi: `{args.asr_manifest}`; çeviri kümesi: `{args.mt_manifest}` (ayar dilimi dışında)",
          "- çözme: açgözlü (bütün çeviri modelleri); çeviri bağlamı 4096; cümle sonu eşiği 800 ms",
          f"- bu çağrının süresi: {secs:.0f} sn (atlanan yapılandırmalar dahil)", ""]
    if asr:
        md += ["## Yazıya dökme WER", "", "| yapılandırma | durum | AMI | GigaSpeech | ortalama | yayımlanmış AMI | ±2 içinde |",
               "|---|---|---|---|---|---|---|"]
        wers: dict[str, float] = {}
        for name, r in asr.items():
            s = r.summary or {}
            w = s.get("wer") if isinstance(s.get("wer"), dict) else {}
            assert isinstance(w, dict)
            ami = float(w["ami"]["wer"]) if isinstance(w.get("ami"), dict) else None
            giga = float(w["gigaspeech"]["wer"]) if isinstance(w.get("gigaspeech"), dict) else None
            mean = s.get("wer_mean_of_sets")
            if isinstance(mean, (int, float)):
                wers[name] = float(mean)
            parts = name.split("-")
            key = (parts[0], int(parts[2].replace("ms", "")) if parts[2].endswith("ms") else 0)
            pub = PUBLISHED_AMI.get(key)
            within = "-" if pub is None or ami is None else ("evet" if abs(ami - pub) <= TOLERANCE else "HAYIR (D10: önce normalleştirici)")
            md.append(f"| {name} | {r.status} | {fmt(ami)} | {fmt(giga)} | {mean if mean is not None else '-'} | {pub or '-'} | {within} |")
        md += ["", "Sıra sınaması (D7, beklenen: WER 160 ≥ 560 ≥ 1120 ms):"]
        for m in ("A1", "A2"):
            seq = [wers.get(f"{m}-gpu-{c}ms-eou800") for c in (160, 560, 1120)]
            if all(v is not None for v in seq):
                ok = seq[0] >= seq[1] >= seq[2]  # type: ignore[operator]
                md.append(f"- {m} GPU: {seq} → {'beklenen sırada' if ok else 'SIRA TERS: ölçüm şüpheli (KART)'}")
        md.append("")
    if mt:
        md += ["## Çeviri chrF++", "", "| model | durum | chrF++ | alan bazında | bağlam | M3 biçimi | cihaz | boş çıktı |",
               "|---|---|---|---|---|---|---|---|"]
        for m, r in mt.items():
            s = r.summary or {}
            md.append(f"| {m} | {r.status} | {s.get('chrf_pp', '-')} | {json.dumps(s.get('chrf_pp_by_domain'), ensure_ascii=False)} | "
                      f"{s.get('ctx') or '-'} | {s.get('m3_format') or '-'} | {s.get('device', '-')} | {s.get('empty_outputs', '-')} |")
        md.append("")
    if det:
        md += ["## Belirlenimcilik", ""] + [f"- {x}" for x in det]
    write_text(ROOT / "docs" / "faz1" / f"sonuc-K-{args.tag}.md", "\n".join(md) + "\n")
    print("\n".join(md))


def fmt(v: float | None) -> str:
    return "-" if v is None else f"{v:.2f}"


if __name__ == "__main__":
    sys.exit(main())
