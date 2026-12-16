#!/usr/bin/env python3
"""Blue Kitchen -- deterministic writer for a kitchen-perfume recipe.

Design notes
------------
* The card is data, not print statements: seven rows in reading order
  (headline / top / heart / base / alcohol / method / patch test).
* Arithmetic audit: the seven oils weigh
  0.8 + 0.3 + 0.9 + 0.5 + 0.9 + 0.7 + 0.4 = 4.5 g; adding the
  25.5 g of perfumer's alcohol reaches 30.0 g, i.e. 15% oils.
* No randomness, clock, or network access is involved, so repeated
  runs always produce exactly the same bytes.
"""

import os

# A row is a (prefix, sentence) pair.  An empty prefix means the
# sentence stands alone; otherwise it is emitted as "Prefix: sentence".
CARD_ROWS = (
    (
        "",
        "Blue Kitchen, inspired by Bleu de Chanel (original blend, "
        "not its formula): 30.0 g, 15% oils.",
    ),
    ("Top", "furocoumarin-free lemon oil 0.8 g, mint oil 0.3 g."),
    (
        "Heart",
        "furocoumarin-free grapefruit oil 0.9 g, ginger oil 0.5 g.",
    ),
    (
        "Base",
        "cedarwood oil 0.9 g, sandalwood oil 0.7 g, incense oil 0.4 g.",
    ),
    ("", "Perfumer's alcohol 25.5 g. Total 30.0 g."),
    (
        "",
        "On a 0.1 g scale, tare a dark glass bottle. Add base, then "
        "heart, then top oils, swirling after each layer. Pour in "
        "alcohol slowly, cap and shake 30 seconds. Label and date it. "
        "Macerate 3 weeks in a dark cupboard: shake daily in week 1, "
        "then every few days. Rest 2 days, sniff on paper; if sharp, "
        "wait another week.",
    ),
    (
        "Patch test",
        "dab a drop on your inner forearm, wait 24 hours, and use "
        "only if no itching or redness; keep off broken skin and out "
        "of sun that day.",
    ),
)

FILE_NAME = "entry.txt"
DIRECTORY_VARIABLES = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
DEFAULT_DIRECTORY = "/output"


def pick_directory():
    """First non-empty configured directory wins; else the default."""
    index = 0
    while index < len(DIRECTORY_VARIABLES):
        candidate = os.environ.get(DIRECTORY_VARIABLES[index], "")
        if candidate.strip():
            return candidate
        index += 1
    return DEFAULT_DIRECTORY


def assemble_text(rows=CARD_ROWS):
    """Flatten the row table into one newline-terminated document."""
    lines = []
    for prefix, sentence in rows:
        lines.append(": ".join((prefix, sentence)) if prefix else sentence)
    return os.linesep.join(lines).replace(os.linesep, "\n") + "\n"


def emit():
    """Create the target directory if needed and write the card."""
    directory = pick_directory()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, FILE_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(assemble_text())


if __name__ == "__main__":
    emit()
