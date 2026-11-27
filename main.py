"""Entry program for the make.fun competition "Invent a Word We Need".

Writes one coined word and its one-line definition to /output/entry.txt.

The coined word is "callhearsal": the act of rehearsing a phone call in
your head before dialing, then forgetting every word the moment the other
person answers. A blend of "call" and "rehearsal", it names a small daily
experience English has no single word for.
"""

import os

ENTRY = (
    "callhearsal \u2014 rehearsing a phone call in your head before dialing, "
    "then forgetting every word when they answer."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 140
    characters, not only whitespace.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 140:
        raise ValueError("entry is %d characters, over the 140 limit" % len(text))
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return True


def write_entry(text, path=OUTPUT_PATH):
    validate(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
