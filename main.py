"""One Word for Your Wi-Fi Speed Right Now.

Writes a single short entry to /output/entry.txt: one word that nails
the Wi-Fi speed right now, followed by a punchy note of at most eight
words and at most 100 characters. The whole entry stays inside the
180-character gate. Deterministic, standard library only, no network,
no randomness, no clock reads.
"""

import os

# --- The entry ---------------------------------------------------------
# The word: a glacier moves millimetres a century -- the picture of a
# connection so slow it feels geological.
WORD = "Glacial."

# The note: eight words, thirty-nine characters. The loading bar ages
# faster than the person watching it -- the same slowness, seen from
# the other side of the screen.
NOTE = "The loading bar aged faster than I did."

# --- Gate limits, straight from the bounty rules -----------------------
MAX_TOTAL_CHARS = 180
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the entry: the word, a newline, then the note."""
    return WORD + "\n" + NOTE


def validate_entry(entry: str) -> None:
    """Check the entry against every gate rule; raise ValueError if any fails."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) > MAX_TOTAL_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(entry), MAX_TOTAL_CHARS)
        )
    if len(WORD.split()) != 1:
        raise ValueError("the word must be exactly one word")
    note_words = NOTE.split()
    if len(note_words) > MAX_NOTE_WORDS:
        raise ValueError(
            "note has %d words, over the %d-word limit"
            % (len(note_words), MAX_NOTE_WORDS)
        )
    if len(NOTE) > MAX_NOTE_CHARS:
        raise ValueError(
            "note is %d characters, over the %d-character limit"
            % (len(NOTE), MAX_NOTE_CHARS)
        )


def main() -> None:
    """Build the entry, validate it against the gate, write it out."""
    entry = build_entry()
    validate_entry(entry)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print("wrote %d characters to %s" % (len(entry), OUTPUT_PATH))
    print("word: %s | note words: %d | note chars: %d"
          % (WORD, len(NOTE.split()), len(NOTE)))


if __name__ == "__main__":
    main()
