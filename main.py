"""One Word Monday — make.fun entry.

The entry is a single word summing up a Monday: "reboot".
Monday is the week's hard reboot: everything restarts at once,
nothing is warmed up yet, and you are expected to be fully
operational anyway. Fresh, instantly recognisable, and it works
alone — no explanation needed.

Writes the word to /output/entry.txt and self-checks it against
the competition gate (UTF-8 text, 1-16 characters, not only
whitespace) before exiting.
"""

import os
import unicodedata

ENTRY = "reboot"
OUTPUT_PATH = "/output/entry.txt"


def validate(word):
    """Check the word against the competition gate.

    The gate requires UTF-8 text of 1-16 characters, not only
    whitespace, and the entry must be a single word or emoji.
    Beyond the gate, reject anything a judge could not read as
    one word: control characters, invisible format characters,
    and combining marks that would render as nothing on their own.
    """
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(word) <= 16:
        raise ValueError("entry must be 1-16 characters, got %d" % len(word))
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if word != word.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be a single word")
    for ch in word:
        category = unicodedata.category(ch)
        if category.startswith("C"):
            raise ValueError("entry must not contain control/format characters")
    if unicodedata.category(word[0]) == "Mn":
        raise ValueError("entry must not start with a combining mark")
    if unicodedata.normalize("NFC", word) != word:
        raise ValueError("entry must be in NFC normal form")
    word.encode("utf-8")  # must be valid UTF-8 text
    return True


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Re-read and re-validate exactly what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    print("wrote %r (%d chars, %d bytes) to %s"
          % (written, len(written), len(written.encode("utf-8")), OUTPUT_PATH))


if __name__ == "__main__":
    main()
