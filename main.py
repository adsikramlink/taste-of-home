#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

One named dish, one specific trick. The trick has to be doable
in any home kitchen tonight, and the line has to read like the
dish smells: rich, glossy, and already on the rice.
"""

import os

DISH = "Grandma's chicken curry"
TRICK = (
    "render the chicken skin first and fry the spice paste in "
    "that golden fat until the whole house smells like Sunday, "
    "then stir the coconut milk in last and never let it boil"
)
PAYOFF = "that glossy, unbroken sauce tastes like home, and the rice knows it"


def build_line():
    """Assemble dish, trick, and payoff into a single line."""
    line = f"{DISH}: {TRICK} - {PAYOFF}."
    return line


def validate(line):
    """One line only, with the dish named before the trick."""
    if "\n" in line.strip():
        raise ValueError("the entry must stay on one line")
    if not line.startswith(DISH):
        raise ValueError("name the dish first")
    if "never let it boil" not in line:
        raise ValueError("the trick lost its sharpest detail")
    if len(line) > 280:
        raise ValueError(f"line is {len(line)} chars, keep it tight")


def write_entry(line):
    """Write to /output when the harness provides it, else local."""
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError:
            continue
    return None


def main():
    line = build_line()
    validate(line)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
