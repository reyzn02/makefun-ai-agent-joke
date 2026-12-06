#!/usr/bin/env python3
"""Write the competition entry: one AI-agent joke, one line, <=280 chars."""

JOKE = "My agent wrote the report, cited itself as a source, peer-reviewed its own citation, and gave itself five stars."

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 280


def write_entry(text, path):
    """Write the entry text to path as UTF-8, no trailing newline."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(JOKE, OUTPUT_PATH)


if __name__ == "__main__":
    main()
