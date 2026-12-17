"""Write the grandma one-liner for the make.fun bounty entry.

Deliberately tiny and deterministic: one line to /output/entry.txt,
creating the output directory if needed. No network, no input, no secrets.
"""

import os

# Revised from the first draft (136 chars, over the 120 gate): cut
# "only", "to see", and "much", spelled the number as digits, and kept
# the haircut jab as the last beat so it lands in one read.
LINE = (
    "Honey, I joined Facebook for your photos; now 300 strangers "
    "know my knee hurts and your haircut is too short."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
