#!/usr/bin/env python3
"""Remux room unlock + celebration clips into a short TPT video preview (optional)."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from product import PRODUCT

_MAX_SECONDS = 60


def _accepted_media_dir() -> Path | None:
    base = Path(getattr(PRODUCT, "output_dir", "output")).parent / "assets" / "generated" / "accepted"
    return base if base.is_dir() else None


def _pick_clips(media_dir: Path) -> list[Path]:
    clips: list[Path] = []
    for pattern in ("room*.mp4", "celebration.mp4", "final.mp4"):
        clips.extend(sorted(media_dir.glob(pattern)))
    return [p for p in clips if p.is_file()]


def build_preview_video() -> Path | None:
    if not shutil.which("ffmpeg"):
        print("Skip preview video — ffmpeg not installed")
        return None
    media_dir = _accepted_media_dir()
    if not media_dir:
        print("Skip preview video — no assets/generated/accepted/")
        return None
    clips = _pick_clips(media_dir)
    if not clips:
        print("Skip preview video — no MP4 clips found")
        return None

    out = Path(PRODUCT.output_dir) / "TPT_Preview_Video.mp4"
    list_file = Path(PRODUCT.output_dir) / ".preview_concat.txt"
    lines = []
    total = 0.0
    for clip in clips:
        if total >= _MAX_SECONDS:
            break
        lines.append(f"file '{clip.resolve()}'")
        total += 15.0  # approximate; concat will trim in re-encode
    list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

    cmd = [
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-t", str(_MAX_SECONDS), "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-an", str(out),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    list_file.unlink(missing_ok=True)
    print(f"Saved: {out}")
    return out


def main() -> int:
    build_preview_video()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
