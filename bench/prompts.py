"""Translation prompts, each in the format documented by the model's own card.

The chat messages follow each card; the messages are rendered to a raw prompt
with the chat template embedded in the GGUF (tokenizer.chat_template), using
jinja2 the way Hugging Face transformers does (trim_blocks, lstrip_blocks,
loopcontrols, sandboxed). The raw prompt is then tokenized by llama-server.

Sources (read 2026-11-14):
- M1 Hy-MT2-1.8B: https://huggingface.co/tencent/Hy-MT2-1.8B README, table
  "Hy-MT2 Translation Task Instruction Examples", row "Default Translation",
  English prompt: "Translate the following text into `{target_lang}`. Note that
  you should **only output the translated result without any additional
  explanation**:<br><br>`{source_text}`" (single user message, "our models do
  not have a default system_prompt"). <br> = newline; ** and backticks are
  Markdown emphasis in the card and are not part of the prompt text.
- M2 TranslateGemma-4B: google/translategemma-4b-it card (copied in the
  bullerwins GGUF repo README): one user message whose content is a list with
  exactly one entry {"type": "text", "source_lang_code", "target_lang_code",
  "text"}; the template builds the instruction itself.
- M3 Riva-Translate-4B-Instruct-v2: https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2
  README: system message = language-pair tag ("en-tr: English to Turkish"),
  user message = the text; the template turns them into
  "You are an expert at translating text from English to Turkish." /
  "What is the Turkish translation of the sentence: ...".
- M4 NLLB-200 (CTranslate2): CTranslate2 docs/guides/transformers.md, NLLB
  section: source = tokenizer.convert_ids_to_tokens(tokenizer.encode(text)) with
  src_lang="eng_Latn" (the NLLB tokenizer yields [src_lang] + pieces + ["</s>"]),
  target_prefix = [tgt_lang], first output token (the language code) dropped.
  Reproduced with sentencepiece directly so transformers is not needed.
"""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from pathlib import Path

from gguf import GGUFReader
from jinja2.ext import loopcontrols
from jinja2.sandbox import ImmutableSandboxedEnvironment

HYMT2_DEFAULT_EN = ("Translate the following text into {target_lang}. Note that you should only output the "
                    "translated result without any additional explanation:\n\n{source_text}")


@dataclass
class TemplateInfo:
    template: str
    bos_text: str
    eos_text: str


def read_template(gguf_path: Path) -> TemplateInfo:
    r = GGUFReader(str(gguf_path))

    def val(key: str) -> object:
        f = r.fields.get(key)
        return None if f is None else f.contents()

    toks = val("tokenizer.ggml.tokens")
    assert isinstance(toks, list)
    bos_id, eos_id = val("tokenizer.ggml.bos_token_id"), val("tokenizer.ggml.eos_token_id")
    tmpl = val("tokenizer.chat_template")
    if not isinstance(tmpl, str):
        raise SystemExit(f"{gguf_path.name}: no tokenizer.chat_template in GGUF")
    bos = str(toks[bos_id]) if isinstance(bos_id, int) else ""
    eos = str(toks[eos_id]) if isinstance(eos_id, int) else ""
    return TemplateInfo(tmpl, bos, eos)


def _raise(msg: str) -> None:
    raise ValueError(msg)


def render(info: TemplateInfo, messages: list[dict[str, object]]) -> str:
    env = ImmutableSandboxedEnvironment(trim_blocks=True, lstrip_blocks=True, extensions=[loopcontrols])
    env.globals["raise_exception"] = _raise
    env.globals["strftime_now"] = lambda fmt: dt.datetime.now().strftime(fmt)
    return env.from_string(info.template).render(messages=messages, add_generation_prompt=True,
                                                 bos_token=info.bos_text, eos_token=info.eos_text)


def messages_for(model: str, source: str) -> list[dict[str, object]]:
    if model.startswith("M1"):
        return [{"role": "user", "content": HYMT2_DEFAULT_EN.format(target_lang="Turkish", source_text=source)}]
    if model == "M2":
        return [{"role": "user", "content": [{"type": "text", "source_lang_code": "en",
                                              "target_lang_code": "tr", "text": source}]}]
    if model == "M3":
        return [{"role": "system", "content": "en-tr"}, {"role": "user", "content": source}]
    raise ValueError(f"no chat prompt for {model}")


# --- KART v2 D2: M3 has three official prompt formats; one is chosen on the tuning slice ---
TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
M3_FORMATS = ("readme", "tokcfg", "jinja")  # files written by fetch_riva_templates.py
M3_SELECTION = Path(__file__).resolve().parent.parent / "docs" / "faz1" / "m3-istem-secimi.json"


def selected_m3_format() -> str:
    """The M3 format chosen on the tuning slice (written by bench/tune_m3.py)."""
    import json  # noqa: PLC0415

    if not M3_SELECTION.exists():
        raise SystemExit(f"{M3_SELECTION.name} missing: run bench/tune_m3.py first (KART v2 D2)")
    fmt = str(json.loads(M3_SELECTION.read_text(encoding="utf-8"))["selected"])
    if fmt not in M3_FORMATS:
        raise SystemExit(f"bad M3 format in {M3_SELECTION.name}: {fmt}")
    return fmt


def template_for(model: str, gguf_path: Path, m3_format: str = "selected") -> TemplateInfo:
    """GGUF-embedded template, except M3 whose template is one of its three official ones."""
    info = read_template(gguf_path)
    if model != "M3":
        return info
    fmt = selected_m3_format() if m3_format == "selected" else m3_format
    if fmt not in M3_FORMATS:
        raise SystemExit(f"unknown M3 format {fmt}")
    text = (TEMPLATES_DIR / f"riva_{fmt}.jinja").read_bytes().decode("utf-8")
    return TemplateInfo(text, info.bos_text, info.eos_text)
