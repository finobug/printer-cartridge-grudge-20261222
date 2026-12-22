"""Printer-jam entry: a cartridge-grudge revenge timed at 8:59.

The printer endures six months of being shaken for one more page
under the guise of a life hack, then retaliates at the worst
possible minute by eating the signature page of a contract.
"""

import os
from pathlib import Path

TEXT = "You shook my 'empty' cartridge for six months and called it a life hack, so at 8:59 I ate your contract's signature page."
assert 0 < len(TEXT) <= 160, "entry must fit the 160-character limit"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
