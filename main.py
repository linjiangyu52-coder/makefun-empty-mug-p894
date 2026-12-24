"""Empty Mug, 3 PM: The Refill Text - make.fun entry.

Writes one short text message, as if sent by an empty desk coffee mug
at 3 PM begging its owner for an afternoon refill, to /output/entry.txt.

The joke: the mug has taken over the owner's calendar, cancelled the
dreaded "quick sync", and booked a mandatory refill appointment instead,
because the owner has been rereading the same spreadsheet row.
"""

import os

TEXT = (
    "3 PM. I cancelled your 'quick sync' and booked us 10 minutes at the "
    "coffee machine. I'm empty, you're rereading row 412. "
    "Refill: attendance mandatory."
)


def validate(text: str) -> None:
    """The gate: UTF-8 text of 1 to 159 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry must be 1-159 chars, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(TEXT)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {len(TEXT)} chars to {path}: {TEXT}")


if __name__ == "__main__":
    main()
