"""The Printer's Defence: one first-person excuse, written to entry.txt."""

import os
from pathlib import Path


PLEA = (
    "In my defence, your document was called 'final_FINAL_v9'. "
    "I jammed before I could become an accomplice."
)


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # The gate allows 1-200 characters; keep the plea inside it.
    assert 1 <= len(PLEA) <= 200
    output_path().write_text(PLEA + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
