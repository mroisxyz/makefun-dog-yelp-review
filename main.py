"""A Dog's One-Line Yelp Review: writes the dog's review to entry.txt."""

import os
from pathlib import Path

ENTRY = "★★★★★ Dropped cheese. No plate, no warning, straight to the floor, plus the human said a word I now repeat at guests. Fast delivery, generous portion. Would eat again."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
