"""What Your Phone Battery Really Thinks of You Wins entry.

Writes one line, 18 words and inside the 200-character gate, in the
voice of a phone battery down to its last 3% charge, to
/output/entry.txt.
"""

import os

LINE = (
    "3% left: you spent me on a hotspot, a flashlight, and filming "
    "fireworks you'll never watch. Bold budgeting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
