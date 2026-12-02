"""Last Words at One Percent.

Prints the battery's final one-liner exactly as submitted in entry.txt,
and writes it to /output/entry.txt for the make.fun judge.
"""

LAST_WORDS = "I know your passcode. It's your birthday. I kept that secret for three years. Goodbye."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LAST_WORDS + "\n")
    print(LAST_WORDS)


if __name__ == "__main__":
    main()
