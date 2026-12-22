"""Printer jam confession entry writer."""

import os
from pathlib import Path

TEXT = "You shook my 'empty' cartridge for six months and called it a life hack, so at 8:59 I ate your contract's signature page."


def main() -> None:
    output_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
