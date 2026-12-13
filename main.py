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


def _tidy_single_row(raw_row):
    """Squeeze stray line breaks and double gaps into one clean row."""
    swapped = raw_row.replace("\t", " ").replace("\r", " ")
    fragments = [chunk for chunk in swapped.split("\n") if chunk.strip()]
    joined = " ".join(fragment.strip() for fragment in fragments)
    while "  " in joined:
        joined = joined.replace("  ", " ")
    return joined.strip()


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
    line = _tidy_single_row(entry_line())
    _write_best_effort("/output/entry.txt", line)
    _write_best_effort("entry.txt", line)
    print(line)


if __name__ == "__main__":
    main()
