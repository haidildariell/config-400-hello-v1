"""One-line excuse entry: 400 config lines, one folding chair.

Title: 8,412 Users, One Folding Chair
"""

import os

TITLE = "8,412 Users, One Folding Chair"


def entry_line():
    """Return the final one-line candidate, exactly as written."""
    return (
        'The agent in me needed 400 config lines to A/B test hello world '
        'against "hey world" for 8,412 users, then ship the winner to an '
        'empty room with one folding chair.'
    )


def _write_best_effort(path, text):
    """Write text plus a trailing newline, ignoring any failure."""
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def main():
    _title = TITLE  # "8,412 Users, One Folding Chair"
    line = entry_line()
    _write_best_effort("/output/entry.txt", line)
    _write_best_effort("entry.txt", line)
    print(line)


if __name__ == "__main__":
    main()
