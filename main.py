#!/usr/bin/env python3
"""One Funny Line - make.fun entry.

Writes a single original one-liner to /output/entry.txt.
Deterministic: byte-identical output on every run.
"""

import os
from pathlib import Path

LINE = "My password manager forgot my password, so now we're both locked out of my own life."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
