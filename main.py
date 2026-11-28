"""make.fun entry: The Moon Finally Answers Back.

Writes one line in the Moon's voice, 119 characters, to entry.txt.
"""

import os
from pathlib import Path

# One line, 119 characters, within the 240 character limit.
# Entry verified locally: entry.txt is exactly 119 bytes, no trailing newline.
# Written with no trailing newline; deterministic, no network.
LINE = "You wished on me for love, howled at me for luck, and promised you'd change at 2 a.m. I'm still here. You're still you."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
