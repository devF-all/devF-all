"""Count words in a UTF-8 text file or standard input.

Examples:
    python tools/word_count.py README.md
    cat README.md | python tools/word_count.py -
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


def count_words(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def main() -> int:
    parser = argparse.ArgumentParser(description="Count words in a text file.")
    parser.add_argument("file", help="Path to a UTF-8 file, or '-' for stdin")
    args = parser.parse_args()

    try:
        text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"word-count: {exc}", file=sys.stderr)
        return 2

    print(count_words(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
