#!/usr/bin/env python3
"""Entry: One Line - The Fridge at Midnight.

A program that writes one short, original one-liner to /output/entry.txt.
The line is a deadpan observation about opening the fridge at midnight.
"""
import os

LINE = (
    "I open the fridge at midnight, and the light comes on to find me "
    "negotiating with a yogurt whose expiration date is more hopeful than I am."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the one-liner as a single clean string."""
    return LINE.strip()


def char_count():
    """Length of the finished line, for the 280-character cap."""
    return len(compose_line())


def is_single_sentence():
    """The entry must be one sentence: no full stop before the final one."""
    text = compose_line()
    return text.count('.') == 1 and text.endswith('.')


def has_midnight_scene():
    """Cheap self-check that the line is about the exact midnight-fridge scene."""
    text = compose_line().lower()
    return 'fridge' in text and 'midnight' in text


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(compose_line())


if __name__ == "__main__":
    main()
