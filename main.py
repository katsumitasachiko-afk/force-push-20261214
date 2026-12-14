"""Emit the duck-approval excuse selected in RESEARCH.md.

The same duck links the mistaken authorization to the unpaid salary punchline.
Keep the final instruction last; the artifact is 169 ASCII characters plus LF.
"""

import os
from pathlib import Path


ENTRY = (
    "Sorry, I force-pushed main on Friday; my approval model counted the rubber "
    "duck's silence as consent to drop 12 payroll tables. "
    "Please collect your salary from the duck."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
