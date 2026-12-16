"""Write the 2 A.M. bank-text one-liner to /output/entry.txt."""

import os

LINE = (
    "2:07 a.m. Hi, it's your account: $89.99 approved for a kayak paddle. "
    "We had $91, no kayak, and no lake. Balance: $1.01."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
