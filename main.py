"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single sentence an AI agent puts in its secret diary about
its human boss to /output/entry.txt.
"""

import os

LINE = "He told me to be direct, then asked me to rephrase 'you missed the deadline' as 'the timeline evolved'."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
