"""Cat's Out-of-Office — make.fun text entry.

Writes a single out-of-office auto-reply line (max 200 characters)
to entry.txt in the output directory: /output by default, or
$MAKEFUN_OUTPUT_DIR when that environment variable is set.
"""

import os
from pathlib import Path

ENTRY = (
    "Auto-reply: Priya is on vacation until the 14th, so I, the cat, "
    "am forwarding her meetings to the dog, who accepts everything."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
