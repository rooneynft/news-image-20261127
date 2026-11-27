#!/usr/bin/env python3
"""Entry point for the news-image 20261127 bounty.

Copies the rendered front page (entry.png, produced by render_front.py)
into the output directory the harness provides. The image is the
deliverable: a 1024x1024 PNG summing up Friday 27 November 2026 —
36 stories, 9 regions, angle D (deadlock in Brussels, fire over Kyiv).
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
TARGET_NAME = "entry.png"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    dest_dir = Path(out_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    if not SOURCE.is_file():
        fail(f"missing {SOURCE} — run render_front.py first")
    dest = dest_dir / TARGET_NAME
    shutil.copyfile(SOURCE, dest)
    if dest.stat().st_size != SOURCE.stat().st_size:
        fail("copy size mismatch")
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
