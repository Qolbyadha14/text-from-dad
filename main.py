#!/usr/bin/env python3
"""Text From Dad -- make.fun entry.

Writes one line to ``entry.txt`` in the output directory: the reply a
dad fires back when his kid texts that the plane has landed. He is
already circling the terminal, mother has packed for a road trip
instead of a 40-minute drive, and his patience has a two-minute fuse
with a replacement child at the end of it.

The angle came from scanning the field's submission titles only:
thermostat standoffs, oil and tire-pressure lectures, caps-lock and
one-letter "K." replies, soup in the fridge and the missing 10mm
socket were already crowded, while the airport pickup loop -- a
dad ritual as old as Departures itself -- was untouched. Two
concrete numbers carry the setup (40 minutes, fourth loop, then a
2-minute ultimatum) and the twist lands in the final clause, using
the full 160-character budget with nothing padded.

Deterministic by construction: no network, no randomness, no clock,
no model call. Running it twice produces byte-identical output.
"""

import os

# The entry line, kept as one literal so the text reviewed here is
# exactly the text the judge reads.
ENTRY = (
    "Your mother packed sandwiches and a cooler for a 40-minute "
    "drive. Fourth loop past Departures. Be outside in 2 minutes "
    "or I'm adopting whoever's standing there."
)

# Sealed-scorer gate from the kit rules: UTF-8 text of 1 to 160
# characters, not only white space. Only a valid entry is judged.
MAX_CHARS = 160


def output_dir() -> str:
    """Directory the grader reads ``entry.txt`` from.

    Honours MAKEFUN_OUTPUT_DIR when set (local runs, kit harness),
    otherwise the sealed scorer's /output.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def checked_entry() -> str:
    """Return the entry after proving it passes the gate.

    Mirrors the scorer (1-160 UTF-8 characters, not only white
    space) and pins the brief: a single line, the airport-loop
    setup with its concrete numbers, and the adoption twist kept
    in the final clause where it lands.
    """
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry is only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "{" in line or "}" in line:
        raise ValueError("entry still contains a template placeholder")
    line.encode("utf-8").decode("utf-8")
    for marker in ("sandwiches", "40-minute", "Fourth loop", "2 minutes"):
        if marker not in line:
            raise ValueError(f"entry lost its setup marker: {marker!r}")
    if not line.endswith("adopting whoever's standing there."):
        raise ValueError("entry must end on the final-clause twist")
    return line


def main() -> None:
    line = checked_entry()
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
