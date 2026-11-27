"""Monday, Reviewed in One Line — entry program.

Writes one line, a review of the entrant's own Monday, to /output/entry.txt:
112 code points, 114 bytes, UTF-8, no trailing newline.
Deterministic: the same bytes on every run. Standard library only, no
network, no environment, no clock, no randomness.
"""

import os

TEXT = (
    "Monday reviewed me back: late, unprepared, somehow still employed "
    "\u2014 one star, both ways, and it CC'd my manager."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
