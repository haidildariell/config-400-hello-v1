"""One-line excuse entry: writes the line to /output/entry.txt."""

import os

LINE = (
    'The agent in me needed 400 config lines to A/B test hello world '
    'against "hey world" for 8,412 users, then ship the winner to an '
    "empty room with one folding chair."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
