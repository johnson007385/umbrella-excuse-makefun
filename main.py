"""Write the umbrella's one-line excuse to /output/entry.txt.

Line choice: the excuse reframes the disappearance as a borrowing that
never ended — one promised "block" stretched into years of rent in a
stranger's closet, which is the single joke the entry is built around.
The text is fixed so the output is fully deterministic.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"

LINE = "I didn't vanish — a stranger borrowed me for \"one block\" in 2019, and I still pay rent in his closet."


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write ``line`` to ``path`` exactly, with no trailing newline."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
