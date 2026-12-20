"""Write the one-line sick-day excuse to entry.txt.

The line is fixed and deterministic: 105 characters, a single line,
written as UTF-8 with no trailing newline to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I can't come in today \u2014 I tried to get out of bed "
    "and my body immediately filed for workers' comp."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
