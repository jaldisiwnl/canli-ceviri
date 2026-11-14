"""One translation candidate -> chrF++ (total + per domain), time per sentence, memory.

M1-M3 run in llama-server (one server at a time, all layers on the GPU unless
--cpu). Prompts come from prompts.py (each model's own card format). Decoding is
greedy (temperature 0, top_k 1) for every model so the run is deterministic;
TranslateGemma's card example uses do_sample=False, the Hy-MT2 card recommends
sampling (temperature 0.7) - see GUNLUK "Gozlemler".
M4 (NLLB-200 1.3B, CTranslate2 int8, CPU) runs in-process.

Time per sentence: wall time of one /completion request with the model warm
(--warmup sentences first, not counted), median and p90.

Usage:
  python bench/mt_bench.py --model M1q8 --manifest testdata/small/mt.jsonl --tag small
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
from prompts import messages_for, read_template, render
from servers import MemSampler, Server, gpu_baseline_mib, post_json

PORT = 8181
N_PREDICT = 512  # longest WMT24++ en source is a short paragraph; 512 tokens is ample and bounds runaway output
CTX = 4096  # prompt + output fit comfortably; llama-server default would allocate the model's full context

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
    def __init__(self, model: str, gguf: Path) -> None:
        self.model = model
        self.info = read_template(gguf)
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
    """M4 via CTranslate2 (CPU). Needs the ctranslate2 package, which is NOT installed (see GUNLUK)."""

    def __init__(self, model_dir: Path) -> None:
        try:
            import ctranslate2  # noqa: PLC0415
            import sentencepiece  # noqa: PLC0415
        except ImportError as exc:
            raise SystemExit(f"M4 unavailable: {exc}. The only PyPI Windows ctranslate2 wheel is a CUDA build; "
                             "the task boundary forbids installing it (GUNLUK, M4 karari).") from exc
        self.tr = ctranslate2.Translator(str(model_dir), device="cpu", compute_type="int8")
        self.sp = sentencepiece.SentencePieceProcessor(model_file=str(model_dir / "sentencepiece.bpe.model"))

    def translate(self, src: str) -> tuple[str, dict[str, object]]:
        source = ["eng_Latn"] + self.sp.encode(src, out_type=str) + ["</s>"]
        res = self.tr.translate_batch([source], target_prefix=[["tur_Latn"]], beam_size=1, max_decoding_length=N_PREDICT)
        return self.sp.decode(res[0].hypotheses[0][1:]).strip(), {}


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=sorted(CANDIDATES), required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--tag", default="run")
    ap.add_argument("--warmup", type=int, default=3)
    ap.add_argument("--cpu", action="store_true", help="llama-server with -ngl 0")
    ap.add_argument("--show-prompt", action="store_true")
    args = ap.parse_args()

    rows = read_jsonl(ROOT / args.manifest)
    name = args.model + ("-cpu" if args.cpu else "")
    out_dir = OUT / "mt" / args.tag / name
    out_dir.mkdir(parents=True, exist_ok=True)
    model_path = MODELS / "mt" / CANDIDATES[args.model]
    baseline = gpu_baseline_mib()
    srv: Server | None = None
    summary: dict[str, object] = {"config": name, "model_file": model_path.name, "manifest": args.manifest,
                                  "started": dt.datetime.now().astimezone().isoformat(timespec="seconds")}
    if args.model == "M4":
        sampler = MemSampler([os.getpid()], baseline)  # M4 runs in this process
        sampler.start()
        translator: LlamaTranslator | NllbTranslator = NllbTranslator(model_path)
    else:
        cmd = [str(LLAMA_SERVER), "-m", str(model_path), "--host", "127.0.0.1", "--port", str(PORT),
               "-ngl", "0" if args.cpu else "99", "-c", str(CTX), "-np", "1", "--no-webui"]
        summary["server_cmd"] = " ".join(cmd)
        srv = Server("llama-server", cmd, f"http://127.0.0.1:{PORT}/health", log_path=out_dir / "server.log")
        srv.start()
        summary["load_seconds"] = round(srv.load_seconds, 2)
        sampler = MemSampler([srv.pid], baseline)
        sampler.start()
        translator = LlamaTranslator(args.model, model_path)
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
            out_rows.append({"id": r["id"], "domain": r.get("domain"), "source": r["source"], "ref": r["target"],
                             "hyp": hyp, "seconds": round(dt_s, 4),
                             "prompt_tokens": timings.get("prompt_n"), "gen_tokens": timings.get("predicted_n")})
        write_jsonl(out_dir / "hyps.jsonl", out_rows)
        refs = [str(r["target"]) for r in rows]
        summary["n"] = len(rows)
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
