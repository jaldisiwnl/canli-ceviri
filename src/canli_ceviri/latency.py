"""Self-measurement (SARTNAME behaviour 7). Keeps only times and counts - never text.

Per final segment:
- latency_s      = Turkish final shown - end of the segment's last word (audio clock -> wall clock)
- draft_tr_s     = first Turkish draft shown - first English draft shown (None if no Turkish draft)
- draft_before_final: did a Turkish draft appear before the Turkish final?
- max_refresh_gap_s = longest pause between Turkish line updates (draft or final) while the
                      segment was on screen (first English draft -> Turkish final)
"""
from __future__ import annotations

import json
import statistics
import threading
from dataclasses import dataclass, field
from pathlib import Path

from .events import EnDraft, EnDropped, EnFinal, Event, TrDraft, TrFinal


@dataclass
class SegTimes:
    en_first: float | None = None
    en_final: float | None = None
    audio_end: float | None = None
    tr_updates: list[float] = field(default_factory=list)
    tr_first_draft: float | None = None
    tr_final: float | None = None
    dropped: bool = False


def pct(vals: list[float], q: float) -> float:
    s = sorted(vals)
    k = (len(s) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


class LatencyRecorder:
    def __init__(self) -> None:
        self.segs: dict[int, SegTimes] = {}
        self._lock = threading.Lock()

    def __call__(self, ev: Event) -> None:
        with self._lock:
            if isinstance(ev, (EnDraft, EnFinal, EnDropped, TrDraft, TrFinal)):
                s = self.segs.setdefault(ev.seg, SegTimes())
            else:
                return
            if isinstance(ev, EnDraft) and s.en_first is None:
                s.en_first = ev.t
            elif isinstance(ev, EnFinal):
                s.en_final = ev.t
                s.audio_end = ev.audio_end
                if s.en_first is None:
                    s.en_first = ev.t
            elif isinstance(ev, EnDropped):
                s.dropped = True
            elif isinstance(ev, TrDraft):
                s.tr_updates.append(ev.t)
                if s.tr_first_draft is None:
                    s.tr_first_draft = ev.t
            elif isinstance(ev, TrFinal):
                s.tr_updates.append(ev.t)
                s.tr_final = ev.t

    def rows(self) -> list[dict[str, object]]:
        out = []
        with self._lock:
            for k, s in sorted(self.segs.items()):
                if s.tr_final is None:
                    continue
                pts = [p for p in [s.en_first, *s.tr_updates] if p is not None]
                gaps = [b - a for a, b in zip(pts, pts[1:])]
                out.append({
                    "seg": k,
                    "latency_s": round(s.tr_final - s.audio_end, 4) if s.audio_end is not None else None,
                    "draft_tr_s": round(s.tr_first_draft - s.en_first, 4) if s.tr_first_draft and s.en_first else None,
                    "draft_before_final": s.tr_first_draft is not None and s.tr_first_draft < s.tr_final,
                    "on_screen_s": round(s.tr_final - s.en_first, 4) if s.en_first is not None else None,
                    "max_refresh_gap_s": round(max(gaps), 4) if gaps else None,
                })
        return out

    def summary(self) -> dict[str, object]:
        rows = self.rows()
        lat = [float(r["latency_s"]) for r in rows if r["latency_s"] is not None]  # type: ignore[arg-type]
        drf = [float(r["draft_tr_s"]) for r in rows if r["draft_tr_s"] is not None]  # type: ignore[arg-type]
        gaps = [float(r["max_refresh_gap_s"]) for r in rows if r["max_refresh_gap_s"] is not None]  # type: ignore[arg-type]
        with self._lock:
            dropped = sum(1 for s in self.segs.values() if s.dropped)
            unfinished = sum(1 for s in self.segs.values() if s.en_final is not None and s.tr_final is None)
        return {
            "segments_translated": len(rows), "segments_dropped": dropped, "segments_without_tr_final": unfinished,
            "latency_median_s": round(statistics.median(lat), 3) if lat else None,
            "latency_p90_s": round(pct(lat, 0.9), 3) if lat else None,
            "draft_tr_median_s": round(statistics.median(drf), 3) if drf else None,
            "draft_before_final_ratio": round(sum(1 for r in rows if r["draft_before_final"]) / len(rows), 3) if rows else None,
            "max_refresh_gap_s": round(max(gaps), 3) if gaps else None,
        }

    def save(self, path: Path, extra: dict[str, object]) -> None:
        """Numbers only (project rule: no conversation text on disk)."""
        path.parent.mkdir(parents=True, exist_ok=True)
        data = json.dumps({"summary": self.summary(), "segments": self.rows(), **extra}, ensure_ascii=False, indent=1)
        blob = (data + "\n").encode("utf-8")
        with open(path, "wb") as fh:
            fh.write(blob)


__all__ = ["LatencyRecorder", "SegTimes", "pct"]
