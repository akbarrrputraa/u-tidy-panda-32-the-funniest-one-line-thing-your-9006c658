"""The funniest one-line thing a laptop said before dying.

Writes one original line (1-120 characters) to /output/entry.txt,
deterministically, with no input and no network.
"""

import os

LINE = "1% left, screen flickering — close one tab, just one, so I can die believing in you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
