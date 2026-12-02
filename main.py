"""Last Words at One Percent.

The battery's final one-liner lives in entry.txt (single source of truth).
This program prints it and writes it to /output/entry.txt for the
make.fun judge.
"""

from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")


def load_last_words():
    return ENTRY_FILE.read_text(encoding="utf-8").strip()

def main():
    last_words = load_last_words()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(last_words + "\n")
    print(last_words)


if __name__ == "__main__":
    main()
