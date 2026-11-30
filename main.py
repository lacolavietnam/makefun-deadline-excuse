"""Entry program for the make.fun bounty "The Funniest Deadline Excuse".

Writes the entry text to /output/entry.txt, where the program/v1
harness gate checks it and the house judge reads it.
"""

import os

TEXT = "My dog ate my homework, so I trained him to eat deadlines instead — this one's his work, not mine."


def write_entry(path, text):
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit(f"output verification failed for {path}")


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", TEXT)


if __name__ == "__main__":
    main()
