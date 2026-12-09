#!/usr/bin/env python3
"""The One Instant Noodle Pack, One Genius Upgrade entry.

Writes one plain-text sentence describing the single best upgrade
for a packet of instant noodles, to /output/entry.txt.
Standard library only. Deterministic: the same text is written on
every run.
"""

import os

SENTENCE = "Spoon chili crisp over the steaming noodles so the crackling garlic and dried chilies bloom in the broth, giving every slurp heat, crunch, and a smoky glow."

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    if not 1 <= len(SENTENCE) <= 180:
        raise ValueError(f"sentence must be 1-180 characters, got {len(SENTENCE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
