"""Write one single-sentence error message for an everyday human problem.

Standard library only, no network. Writes the message unchanged to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), UTF-8, no trailing
newline. Refuses to write if the text violates the kit's limits:
one sentence, at most 25 words, 1-180 characters.
"""

import os
import sys

MESSAGE = (
    "Error 410: Sock gone, the dryer returned one sock "
    "and kept the other as a service fee."
)

MAX_WORDS = 25
MAX_CHARS = 180


def main() -> int:
    words = MESSAGE.split()
    if len(words) > MAX_WORDS:
        print(f"refusing to write: {len(words)} words exceeds {MAX_WORDS}", file=sys.stderr)
        return 1
    if not 1 <= len(MESSAGE) <= MAX_CHARS:
        print(f"refusing to write: {len(MESSAGE)} chars outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if MESSAGE.count(".") != 1 or not MESSAGE.endswith("."):
        print("refusing to write: entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
