"""Write one funny line about a New Year's resolution already broken.

Gate: /output/entry.txt must be UTF-8, 1-160 characters, not only
whitespace, a single line. The line is fixed and deterministic:
no network, clock, or randomness is used.
"""

import os

LINE = "My resolution was no snacking after midnight, so I now eat my midnight snacks at 11:58 like a lawyer."
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError if the line would fail the gate."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line length {len(line)} outside 1-160")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
