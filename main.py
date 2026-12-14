"""The Tiny Bouncer: one-line late excuse entry.

Writes a single-sentence excuse to /output/entry.txt.
The joke: the cat is not just in the way, it is working the door,
and the speaker did not make the guest list.
"""

import os

# Final line: tightened so the funny beat lands once, in one clause.
# 83 characters, inside the 1-160 character gate.
LINE = (
    "Sorry I'm late, my cat sat on my keys like a tiny bouncer "
    "and I wasn't on the list."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
