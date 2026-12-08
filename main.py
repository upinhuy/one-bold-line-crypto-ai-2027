#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction about crypto and AI in 2027 to
/output/entry.txt and prints it to stdout.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 200 characters, not only white space, so the program validates
the prediction's length before writing it.
"""

from pathlib import Path

PREDICTION = (
    "In 2027, AI agents will settle more stablecoin volume "
    "than all human traders combined."
)

OUTPUT_PATH = Path("/output/entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text: str) -> str:
    """Check the prediction fits the competition gate (1-200 chars)."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("prediction must not be only white space")
    if not MIN_LENGTH <= len(stripped) <= MAX_LENGTH:
        raise ValueError(
            f"prediction must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(stripped)}"
        )
    if "\n" in stripped:
        raise ValueError("prediction must be a single line")
    return stripped


def main() -> None:
    prediction = validate(PREDICTION)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(prediction + "\n", encoding="utf-8")
    print(prediction)


if __name__ == "__main__":
    main()
