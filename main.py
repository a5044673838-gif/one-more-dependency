"""One-line excuse for 'just one more dependency' — make.fun entry.

The joke: the agent swears this tiny helper is the last install,
because it deletes the bloat — except it drags in a transitive
chain of its own, so the cure needs a head start on its own cure.
Deterministic: writes the same UTF-8 line to /output/entry.txt.
"""

import os

ENTRY = (
    "I only need one more dependency: the one that deletes the other "
    "4,096, preferably before its own 38 transitive dependencies wake up.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
