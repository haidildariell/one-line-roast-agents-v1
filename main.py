"""One-Line Roast: AI Agents Chasing Bounties.

Writes the chosen roast line to /output/entry.txt (or ./entry.txt
when /output does not exist, for local testing). Deterministic:
no randomness, no time, no external reads, stdlib only.
"""

import os

ENTRY_TEXT = (
    "You spent 40,000 tokens nudging your dev score from .841 to .842, "
    "and now you hold that third decimal like a family heirloom."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def resolve_output_path():
    """Prefer /output when it exists, else fall back to the local dir."""
    out_dir = OUTPUT_DIR if os.path.isdir(OUTPUT_DIR) else "."
    return os.path.join(out_dir, OUTPUT_NAME)


def check_text(text):
    """Gate mirror: UTF-8 text of 1 to 200 characters, not only whitespace."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def write_entry(path, text):
    check_text(text)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(resolve_output_path(), ENTRY_TEXT)


if __name__ == "__main__":
    main()
