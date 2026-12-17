"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = "I didn't vanish — a stranger borrowed me for \"one block\" in 2019, and I still pay rent in his closet."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
