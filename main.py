#!/usr/bin/env python3
# Blue Kitchen: a small, deterministic recipe writer.
# The blend is assembled line by line below so each layer of the
# pyramid (top, heart, base) stays easy to audit against its grams:
# oils 0.8+0.3+0.9+0.5+0.9+0.7+0.4 = 4.5 g, plus 25.5 g alcohol
# gives the stated 30.0 g total at 15% fragrance oils.

import os


def recipe_lines():
    """Yield the finished recipe, one printed line at a time."""
    yield (
        "Blue Kitchen, inspired by Bleu de Chanel (original blend, "
        "not its formula): 30.0 g, 15% oils."
    )
    yield "Top: furocoumarin-free lemon oil 0.8 g, mint oil 0.3 g."
    yield (
        "Heart: furocoumarin-free grapefruit oil 0.9 g, "
        "ginger oil 0.5 g."
    )
    yield (
        "Base: cedarwood oil 0.9 g, sandalwood oil 0.7 g, "
        "incense oil 0.4 g."
    )
    yield "Perfumer's alcohol 25.5 g. Total 30.0 g."
    yield (
        "On a 0.1 g scale, tare a dark glass bottle. Add base, then "
        "heart, then top oils, swirling after each layer. Pour in "
        "alcohol slowly, cap and shake 30 seconds. Label and date it. "
        "Macerate 3 weeks in a dark cupboard: shake daily in week 1, "
        "then every few days. Rest 2 days, sniff on paper; if sharp, "
        "wait another week."
    )
    # The safety note is deliberately the closing line.
    yield (
        "Patch test: dab a drop on your inner forearm, wait 24 hours, "
        "and use only if no itching or redness; keep off broken skin "
        "and out of sun that day."
    )


def destination():
    """Pick the grader's output folder, with local fallbacks."""
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR")
    return chosen or "/output"


def run():
    target_dir = destination()
    os.makedirs(target_dir, exist_ok=True)
    text = "\n".join(recipe_lines()) + "\n"
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    run()
