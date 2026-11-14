"""KART v2 D9: blind evaluation window (tkinter). Selim picks the best Turkish translation.

Reads ONLY questions.json (no model names anywhere in it); writes answers.json next to
it (or --answers) after every question, so closing the window and reopening it resumes
at the first unanswered question. The label key (key.json) is never opened here.

Keys: 1-9 = pick "en iyi"; Ctrl+1-9 = toggle "kabul edilemez" on that option;
Enter = save and next; Left arrow = previous question.

Usage: python bench/blind_eval.py out/blind/K/questions.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
import tkinter as tk
from pathlib import Path
from tkinter import font as tkfont

FONT = "Segoe UI"  # Windows UI font with full Turkish coverage


class BlindApp:
    def __init__(self, root: tk.Tk, qpath: Path, apath: Path) -> None:
        self.root = root
        self.questions: list[dict[str, object]] = json.loads(qpath.read_text(encoding="utf-8"))["questions"]
        self.apath = apath
        self.answers: dict[str, dict[str, object]] = {}
        if apath.exists():
            self.answers = json.loads(apath.read_text(encoding="utf-8")).get("answers", {})
        self.idx = next((i for i, q in enumerate(self.questions) if str(q["q"]) not in self.answers), len(self.questions))
        self.best = tk.IntVar(value=0)
        self.bad: list[tk.BooleanVar] = []
        base = tkfont.Font(family=FONT, size=12)
        self.f_text = base
        self.f_src = tkfont.Font(family=FONT, size=13, weight="bold")
        self.f_small = tkfont.Font(family=FONT, size=10)
        root.title("Kör değerlendirme — çeviri karşılaştırma")
        root.configure(bg="#fafafa")
        self.head = tk.Label(root, font=self.f_small, bg="#fafafa", fg="#555", anchor="w")
        self.head.pack(fill="x", padx=16, pady=(12, 0))
        tk.Label(root, text="İngilizce:", font=self.f_small, bg="#fafafa", fg="#555", anchor="w").pack(fill="x", padx=16, pady=(8, 0))
        self.src = tk.Label(root, font=self.f_src, bg="#fafafa", anchor="w", justify="left", wraplength=900)
        self.src.pack(fill="x", padx=16, pady=(0, 10))
        tk.Label(root, text="Hangisi en iyi Türkçe? (rakam tuşu) · Kabul edilemezleri işaretle (Ctrl + rakam)",
                 font=self.f_small, bg="#fafafa", fg="#555", anchor="w").pack(fill="x", padx=16)
        self.box = tk.Frame(root, bg="#fafafa")
        self.box.pack(fill="both", expand=True, padx=16, pady=8)
        bar = tk.Frame(root, bg="#fafafa")
        bar.pack(fill="x", padx=16, pady=(0, 12))
        tk.Button(bar, text="← Önceki", font=self.f_small, command=self.prev).pack(side="left")
        self.status = tk.Label(bar, font=self.f_small, bg="#fafafa", fg="#a33")
        self.status.pack(side="left", padx=12)
        tk.Button(bar, text="Kaydet ve sonraki (Enter)", font=self.f_small, command=self.next).pack(side="right")
        for k in range(1, 10):
            root.bind(str(k), lambda e, k=k: self.pick(k))
            root.bind(f"<Control-Key-{k}>", lambda e, k=k: self.toggle_bad(k))
        root.bind("<Return>", lambda e: self.next())
        root.bind("<Left>", lambda e: self.prev())
        self.show()

    def show(self) -> None:
        for w in self.box.winfo_children():
            w.destroy()
        self.bad = []
        if self.idx >= len(self.questions):
            self.head.config(text=f"{len(self.questions)} / {len(self.questions)} soru")
            self.src.config(text="Bitti, teşekkürler! Pencereyi kapatabilirsin.")
            self.status.config(text="")
            return
        q = self.questions[self.idx]
        prev = self.answers.get(str(q["q"]), {})
        self.head.config(text=f"Soru {self.idx + 1} / {len(self.questions)}   ·   cevaplanan: {len(self.answers)}")
        self.src.config(text=str(q["source"]))
        self.best.set(int(prev.get("best", 0)))  # type: ignore[call-overload]
        bad_prev = set(prev.get("bad", []))  # type: ignore[call-overload]
        opts = q["options"]
        assert isinstance(opts, list)
        for o in opts:
            n = int(o["n"])
            row = tk.Frame(self.box, bg="#fafafa", pady=6)
            row.pack(fill="x")
            tk.Radiobutton(row, text=f"{n}", variable=self.best, value=n, font=self.f_text, bg="#fafafa",
                           anchor="n").pack(side="left", anchor="n")
            tk.Label(row, text=str(o["text"]), font=self.f_text, bg="#fafafa", anchor="w", justify="left",
                     wraplength=720).pack(side="left", fill="x", expand=True, padx=(4, 8))
            v = tk.BooleanVar(value=n in bad_prev)
            self.bad.append(v)
            tk.Checkbutton(row, text="kabul edilemez", variable=v, font=self.f_small, bg="#fafafa").pack(side="right", anchor="n")
        self.status.config(text="")

    def pick(self, k: int) -> None:
        if self.idx < len(self.questions) and k <= len(self.bad):
            self.best.set(k)

    def toggle_bad(self, k: int) -> None:
        if self.idx < len(self.questions) and k <= len(self.bad):
            self.bad[k - 1].set(not self.bad[k - 1].get())

    def save(self) -> None:
        data = {"questions_file": "questions.json", "answers": self.answers,
                "saved": dt.datetime.now().astimezone().isoformat(timespec="seconds")}
        blob = (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        tmp = self.apath.with_suffix(".tmp")
        with open(tmp, "wb") as fh:
            fh.write(blob)
        tmp.replace(self.apath)  # atomic: a crash never leaves a half-written answers file

    def next(self) -> None:
        if self.idx >= len(self.questions):
            return
        if self.best.get() == 0:
            self.status.config(text="Önce en iyi çeviriyi seç (rakam tuşu).")
            return
        q = self.questions[self.idx]
        self.answers[str(q["q"])] = {"best": self.best.get(),
                                     "bad": [i + 1 for i, v in enumerate(self.bad) if v.get()],
                                     "time": dt.datetime.now().astimezone().isoformat(timespec="seconds")}
        self.save()
        self.idx += 1
        self.show()

    def prev(self) -> None:
        if self.idx > 0:
            self.idx -= 1
            self.show()


def screenshot(root: tk.Tk, path: Path) -> None:
    root.update()
    x, y, w, h = root.winfo_rootx(), root.winfo_rooty(), root.winfo_width(), root.winfo_height()
    ps = Path(__file__).resolve().parent / "screenshot.ps1"
    subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", str(ps),
                    str(x), str(y), str(w), str(h), str(path)], check=True, timeout=30)


def selftest(app: BlindApp, root: tk.Tk, shots: Path) -> None:
    """Proof run: drives the real handlers for 3 questions and screenshots each step (answers go to --answers)."""
    shots.mkdir(parents=True, exist_ok=True)
    steps = [(1, [2]), (2, []), (1, [])]
    for n, (best, bad) in enumerate(steps, start=1):
        root.update()
        app.pick(best)
        for b in bad:
            app.toggle_bad(b)
        screenshot(root, shots / f"soru{n}.png")
        app.next()
    root.update()
    screenshot(root, shots / "sonra.png")
    root.destroy()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("questions")
    ap.add_argument("--answers", default="", help="default: answers.json next to questions.json")
    ap.add_argument("--selftest-shots", default="", help="proof mode: answer 3 questions programmatically, save screenshots here")
    args = ap.parse_args()
    if sys.platform == "win32":
        import ctypes  # noqa: PLC0415

        ctypes.windll.shcore.SetProcessDpiAwareness(1)  # physical pixels, so screenshots line up
    qpath = Path(args.questions).resolve()
    apath = Path(args.answers).resolve() if args.answers else qpath.with_name("answers.json")
    root = tk.Tk()
    root.geometry("1000x720+60+60")
    app = BlindApp(root, qpath, apath)
    if args.selftest_shots:
        root.after(500, lambda: selftest(app, root, Path(args.selftest_shots).resolve()))
    root.mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
