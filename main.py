#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now — make.fun entry.

Writes a single short text to /output/entry.txt: one word that nails the
writer's Wi-Fi speed right now, followed by a punchy note of eight words
or fewer. The entry is judged by a comedy editor on instant laugh, vivid
imagery and economy of words, so every word has to earn its place.

The entry:

    Glacial. The loading bar aged faster than I did.

Why this text: "Glacial" is one clean word that instantly pictures Wi-Fi
moving at ice-age speed. The note gives it a concrete image everyone has
lived through — a loading bar creeping along — and twists it into a joke
about the bar outliving the person watching it. No setup, no jargon, no
reference a reader has to already know; the laugh lands on the first read.

Constraints from the bounty (checked here at runtime, so a bad edit fails
loudly instead of producing an invalid entry):
  * whole entry: 1-180 characters, UTF-8, not only whitespace;
  * the note: at most 8 words and at most 100 characters.

Runs with the standard library only, under the grader's flags
`python3 -P -s main.py` (Python 3.13, no network sandbox). Nothing is
imported from beside this file, because -P keeps this file's own folder
off sys.path.
"""

import os
import sys

# ---------------------------------------------------------------------------
# The entry text
# ---------------------------------------------------------------------------

# The one word for the Wi-Fi speed right now.
WORD = "Glacial"

# The punchy note: exactly 8 words, 39 characters.
NOTE = "The loading bar aged faster than I did."

# The full entry: word, full stop, one space, note. 48 characters.
ENTRY = f"{WORD}. {NOTE}"


# ---------------------------------------------------------------------------
# Validation — the gate, checked before anything is written
# ---------------------------------------------------------------------------

MAX_ENTRY_CHARS = 180
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100


def validate(entry: str, note: str) -> None:
    """Raise ValueError if the entry would fail the bounty gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_ENTRY_CHARS} limit"
        )
    note_words = note.split()
    if len(note_words) > MAX_NOTE_WORDS:
        raise ValueError(
            f"note has {len(note_words)} words, over the {MAX_NOTE_WORDS} limit"
        )
    if len(note) > MAX_NOTE_CHARS:
        raise ValueError(
            f"note is {len(note)} characters, over the {MAX_NOTE_CHARS} limit"
        )


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Validate the entry, then write it exactly (no trailing newline)."""
    validate(ENTRY, NOTE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return ENTRY


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def main() -> int:
    try:
        entry = write_entry()
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(entry)} characters to {OUTPUT_PATH}")
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
