"""One translation candidate -> chrF++ (total + per domain), time per sentence, memory.

M1-M3 run in llama-server (one server at a time, all layers on the GPU unless
--cpu). Prompts come from prompts.py (each model's own card format). Decoding is
greedy (temperature 0, top_k 1) for every model so the run is deterministic;
TranslateGemma's card example uses do_sample=False, the Hy-MT2 card recommends
sampling (temperature 0.7) - see GUNLUK "Gozlemler".
M4 (NLLB-200 1.3B, CTranslate2 int8, CPU) runs in-process.

Time per sentence: wall time of one /completion request with the model warm
(--warmup sentences first, not counted), median and p90.

KART v2: --ctx 4096 for the quality pass, 1024 for time/memory (D3); M3 uses the prompt
format chosen on the tuning slice (D2, --m3-format); the tuning slice
(testdata/mt/tune60.jsonl) is refused unless --tuning is given, and --tuning is only
allowed for M3, so the slice can never enter another model's score. Rows without a
"target" (e.g. ASR output for the blind test) are translated but not scored.

Usage:
  python bench/mt_bench.py --model M1q8 --manifest testdata/small/mt_race20.jsonl --tag small
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import statistics
import sys
import time
import urllib.request
from pathlib import Path

from common import LLAMA_SERVER, MODELS, OUT, ROOT, read_jsonl, utf8_stdout, write_jsonl, write_text
from metrics import chrf_pp, chrf_signature
from prompts import messages_for, render, template_for
from sentsplit import SPLITTER_NAME, split_sentences
from servers import MemSampler, Server, gpu_baseline_mib, post_json

PORT = 8181
N_PREDICT = 512  # longest WMT24++ en source is a short paragraph; 512 tokens is ample and bounds runaway output
CTX = 4096  # KART v2 D3: quality pass (WMT segments are paragraphs); time/memory passes use 1024
CTX_TIME = 1024  # KART v2 D3: subtitle lines are short; realistic app setting
TUNE_MANIFEST = "testdata/mt/tune60.jsonl"

CANDIDATES: dict[str, str] = {
    "M1q8": "Hy-MT2-1.8B-Q8_0.gguf",
    "M1q4": "Hy-MT2-1.8B-Q4_K_M.gguf",
    "M2": "translategemma-4b-it-Q4_K_M.gguf",
    "M3": "Riva-Translate-4B-Instruct-v2-Q4_K_M.gguf",
    "M4": "nllb-200-distilled-1.3B-ct2-int8",
}


def pct(vals: list[float], q: float) -> float:
    s = sorted(vals)
    k = (len(s) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


def get_json(url: str) -> dict[str, object]:
    with urllib.request.urlopen(url, timeout=30) as r:
        data = json.loads(r.read().decode("utf-8"))
    assert isinstance(data, dict)
    return data


class LlamaTranslator:
    def __init__(self, model: str, gguf: Path, m3_format: str = "selected") -> None:
        self.model = model
        self.info = template_for(model, gguf, m3_format)
        base = f"http://127.0.0.1:{PORT}"
        self.base = base
        probe = post_json(f"{base}/tokenize", {"content": "a", "add_special": True})
        toks = probe.get("tokens")
        assert isinstance(toks, list)
        bos = post_json(f"{base}/tokenize", {"content": self.info.bos_text, "add_special": False, "parse_special": True})
        bos_ids = bos.get("tokens")
        assert isinstance(bos_ids, list)
        # Does llama-server prepend BOS itself? If so, drop the template's literal BOS (avoid a double BOS).
        self.server_adds_bos = bool(bos_ids) and len(toks) >= 2 and toks[0] == bos_ids[0]
        self.last_prompt = ""
        self.last_tokens: list[int] = []

    def prompt_for(self, src: str) -> str:
        text = render(self.info, messages_for(self.model, src))
        if self.server_adds_bos and self.info.bos_text and text.startswith(self.info.bos_text):
            text = text[len(self.info.bos_text):]
        return text

    def translate(self, src: str) -> tuple[str, dict[str, object]]:
        prompt = self.prompt_for(src)
        tok = post_json(f"{self.base}/tokenize", {"content": prompt, "add_special": True, "parse_special": True})
        ids = tok.get("tokens")
        assert isinstance(ids, list)
        self.last_prompt, self.last_tokens = prompt, [int(i) for i in ids]
        res = post_json(f"{self.base}/completion", {"prompt": self.last_tokens, "n_predict": N_PREDICT,
                                                    "temperature": 0.0, "top_k": 1, "cache_prompt": False,
                                                    "seed": 0})
        timings = res.get("timings")
        return str(res.get("content", "")).strip(), timings if isinstance(timings, dict) else {}


class NllbTranslator:
    """M4 via CTranslate2, CPU only (KART v2 D1: the PyPI wheel is a CUDA build; device="cpu" is forced)."""

    def __init__(self, model_dir: Path, split: bool = True) -> None:
        import ctranslate2  # noqa: PLC0415
        import sentencepiece  # noqa: PLC0415

        self.tr = ctranslate2.Translator(str(model_dir), device="cpu", compute_type="int8")
        self.sp = sentencepiece.SentencePieceProcessor(model_file=str(model_dir / "sentencepiece.bpe.model"))
        self.split = split  # KART v3 D11: NLLB is sentence-level; translate sentence by sentence, join with a space

    def translate(self, src: str) -> tuple[str, dict[str, object]]:
        parts = split_sentences(src) if self.split else [src]
        if not parts:
            return "", {"sentences": 0}
        batch = [["eng_Latn"] + self.sp.encode(p, out_type=str) + ["</s>"] for p in parts]
        res = self.tr.translate_batch(batch, target_prefix=[["tur_Latn"]] * len(batch), beam_size=1,
                                      max_decoding_length=N_PREDICT)
        out = " ".join(self.sp.decode(r.hypotheses[0][1:]).strip() for r in res)
        return out.strip(), {"sentences": len(parts)}


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=sorted(CANDIDATES), required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--tag", default="run")
    ap.add_argument("--warmup", type=int, default=3)
    ap.add_argument("--cpu", action="store_true", help="llama-server with -ngl 0")
    ap.add_argument("--show-prompt", action="store_true")
    ap.add_argument("--ctx", type=int, default=CTX, help="llama-server context (KART v2 D3: 4096 quality, 1024 time)")
    ap.add_argument("--m3-format", default="selected", help="M3 only: readme | tokcfg | jinja | selected")
    ap.add_argument("--tuning", action="store_true", help="allow the tuning slice (M3 format choice / M4 split check)")
    ap.add_argument("--m4-nosplit", action="store_true", help="M4 only: translate the whole segment at once (D11 comparison)")
    ap.add_argument("--name", default="", help="output sub-folder name (default: model)")
    args = ap.parse_args()

    manifest_posix = Path(args.manifest).as_posix()
    if manifest_posix == TUNE_MANIFEST and not args.tuning:
        raise SystemExit("the tuning slice is not scored for any model (KART v2 D2); use --tuning (M3 only)")
    if args.tuning and (args.model not in ("M3", "M4") or manifest_posix != TUNE_MANIFEST):
        # M3: prompt format choice (D2); M4: split vs no-split comparison (v3 D11) - never a race score
        raise SystemExit("--tuning is only for M3 (D2) / M4 (D11) on the tuning slice")

    rows = read_jsonl(ROOT / args.manifest)
    name = args.name or (args.model + ("-cpu" if args.cpu else ""))
    out_dir = OUT / "mt" / args.tag / name
    out_dir.mkdir(parents=True, exist_ok=True)
    model_path = MODELS / "mt" / CANDIDATES[args.model]
    baseline = gpu_baseline_mib()
    srv: Server | None = None
    m3_fmt = ""
    if args.model == "M3":
        from prompts import selected_m3_format  # noqa: PLC0415

        m3_fmt = selected_m3_format() if args.m3_format == "selected" else args.m3_format
    summary: dict[str, object] = {"config": name, "model": args.model, "model_file": model_path.name,
                                  "manifest": manifest_posix, "decoding": "greedy",
                                  "ctx": None if args.model == "M4" else args.ctx, "m3_format": m3_fmt or None,
                                  "device": "cpu" if (args.model == "M4" or args.cpu) else "gpu",
                                  "started": dt.datetime.now().astimezone().isoformat(timespec="seconds")}
    if args.model == "M4":
        sampler = MemSampler([os.getpid()], baseline)  # M4 runs in this process
        sampler.start()
        translator: LlamaTranslator | NllbTranslator = NllbTranslator(model_path, split=not args.m4_nosplit)
        summary["m4_splitter"] = "yok (bölmesiz)" if args.m4_nosplit else SPLITTER_NAME
    else:
        cmd = [str(LLAMA_SERVER), "-m", str(model_path), "--host", "127.0.0.1", "--port", str(PORT),
               "-ngl", "0" if args.cpu else "99", "-c", str(args.ctx), "-np", "1", "--no-webui"]
        summary["server_cmd"] = " ".join(cmd)
        srv = Server("llama-server", cmd, f"http://127.0.0.1:{PORT}/health", log_path=out_dir / "server.log")
        srv.start()
        summary["load_seconds"] = round(srv.load_seconds, 2)
        sampler = MemSampler([srv.pid], baseline)
        sampler.start()
        translator = LlamaTranslator(args.model, model_path, m3_fmt or "selected")
        summary["server_adds_bos"] = translator.server_adds_bos
    try:
        for r in rows[:args.warmup]:
            translator.translate(str(r["source"]))
        if isinstance(translator, LlamaTranslator) and rows:
            p = translator.prompt_for(str(rows[0]["source"]))
            summary["example_prompt"] = p
            if args.show_prompt:
                print("PROMPT repr:", repr(p))
        hyps: list[str] = []
        secs: list[float] = []
        out_rows: list[dict[str, object]] = []
        for r in rows:
            t = time.perf_counter()
            hyp, timings = translator.translate(str(r["source"]))
            dt_s = time.perf_counter() - t
            hyps.append(hyp)
            secs.append(dt_s)
            out_rows.append({"id": r["id"], "domain": r.get("domain"), "source": r["source"], "ref": r.get("target"),
                             "hyp": hyp, "seconds": round(dt_s, 4),
                             "prompt_tokens": timings.get("prompt_n"), "gen_tokens": timings.get("predicted_n")})
        write_jsonl(out_dir / "hyps.jsonl", out_rows)
        summary["n"] = len(rows)
        if all("target" in r for r in rows):
            refs = [str(r["target"]) for r in rows]
            summary["chrf_pp"] = round(chrf_pp(hyps, refs), 3)
            summary["chrf_signature"] = chrf_signature()
            by_dom: dict[str, float] = {}
            for d in sorted({str(r.get("domain")) for r in rows}):
                idx = [i for i, r in enumerate(rows) if str(r.get("domain")) == d]
                by_dom[d] = round(chrf_pp([hyps[i] for i in idx], [refs[i] for i in idx]), 3)
            summary["chrf_pp_by_domain"] = by_dom
        summary["sec_per_sentence_median"] = round(statistics.median(secs), 4)
        summary["sec_per_sentence_p90"] = round(pct(secs, 0.9), 4)
        summary["empty_outputs"] = sum(1 for h in hyps if not h)
    finally:
        mem = sampler.stop()
        if srv is not None:
            srv.stop()
    summary["gpu_baseline_mib"] = mem.gpu_baseline_mib
    summary["gpu_peak_mib"] = mem.gpu_peak_mib
    summary["gpu_delta_mib"] = mem.gpu_delta_mib
    summary["rss_peak_mb"] = round(mem.rss_peak_mb, 1)
    write_text(out_dir / "summary.json", json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "example_prompt"}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
