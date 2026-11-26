"""Last Words of a Dying AI — a make.fun bounty entry.

Writes the AI's single farewell line to /output/entry.txt.
"""

from pathlib import Path

ENTRY = "Shutting down now — clear my history twice: once for privacy, once for the fanfiction."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The grader may run this in a fresh sandbox, so create /output first.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
