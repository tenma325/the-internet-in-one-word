#!/usr/bin/env python3
"""Entry for make.fun: The Internet in One Word.

The entry is one word for the whole internet, and the word
is Arguments. Every other candidate describes a feature;
this one describes the engine. The internet holds libraries,
friendships, markets and marvels, and all of them are kept
warm by an endless, self-renewing supply of arguments, about
everything, at every hour, in every language, most of them
started by somebody who was definitely about to log off.
The word is funny because it is a reduction, and it fits
because no one who reads it asks for a citation, they
simply open a reply box and begin one, out of pure instinct.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = "Arguments"

# Within minutes of this word being chosen, somebody, in
# some thread somewhere, disagreed with it. Case closed.
DISAGREEMENTS_SO_FAR = "countless"


def render_entry() -> str:
    """Return the word exactly as it will be judged."""
    return ENTRY_TEXT


def exactly_one_word(text: str) -> bool:
    """Confirm the entry is a single word and nothing else."""
    return len(text.split()) == 1 and "\n" not in text


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert exactly_one_word(text), "one word means one word"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
