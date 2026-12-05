#!/usr/bin/env python3
"""Dustbunny Ranch - a four-line game pitch for The Hundred-Play Pitch Jam.

Writes exactly one pitch (four lines: Name, Hook, Core loop, Why replay)
to ``entry.txt`` inside the output directory the grader provides
(``MAKEFUN_OUTPUT_DIR``, defaulting to ``./output`` for local runs).

Stdlib only. Fully deterministic: the pitch is a constant string, no
clock, no randomness, no network, no input files.
"""

import os
import stat

PITCH = (
    "Dustbunny Ranch\n"
    "Hook: Herd the dust bunnies living under a kid's bed before sunrise, "
    "armed with only a flashlight and a broom.\n"
    "Core loop: Sweep your torchlight across the floorboards, catch a pair "
    "of gleaming eyes in the dark, and flick the bunny toward its burrow "
    "before the cat pounces.\n"
    "Why replay: Every night the furniture sits somewhere new, fresh breeds "
    "show up \u2014 jittery Sparkbuns that split in two, sleepy Mossbuns that "
    "nap mid-chase \u2014 and the cat remembers your tricks, so no two nights "
    "herd the same way.\n"
)


def _validate_pitch() -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    lines = PITCH.rstrip("\n").split("\n")
    if len(lines) != 4:
        raise SystemExit("pitch must be exactly four lines")
    if not 1 <= len(PITCH) <= 800:
        raise SystemExit("pitch must be 1-800 characters")
    if len(PITCH.split()) > 120:
        raise SystemExit("pitch must be at most 120 words")


def main() -> None:
    _validate_pitch()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
