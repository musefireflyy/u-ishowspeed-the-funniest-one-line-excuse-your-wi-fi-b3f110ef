"""The router explains itself, briefly and under protest.

Forty-seven devices asked for bandwidth at once.
Kevin the smart bulb asked loudest, in 4K.
The orange light was not a warning. It was Morse.
Nobody here reads Morse, which is exactly why it worked.
"""

import os
from pathlib import Path

EXCUSE = (
    "I didn't drop you — I quit mid-shift: 47 devices, Kevin the smart "
    "bulb streaming in 4K, and my orange light blinking my resignation "
    "in Morse code."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
