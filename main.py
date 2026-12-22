#!/usr/bin/env python3
"""Printer excuse, shaken empty cartridge revenge on the signature page angle. Stdlib only; writes /output/entry.txt."""
import os

TEXT = "You shook my 'empty' cartridge for six months and called it a life hack, so at 8:59 I ate your contract's signature page."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
