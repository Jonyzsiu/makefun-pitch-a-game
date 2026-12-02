#!/usr/bin/env python3
"""LAST SAVE - a one-line game pitch, written to /output/entry.txt.

The harness (program/v1) runs `python3 main.py` with no network and a
fresh /output directory. This program writes exactly one pitch line of
1-140 characters to /output/entry.txt, then exits.
"""

from pathlib import Path

# The pitch: title, premise, hook, stakes - one line, 139 characters.
PITCH = (
    "LAST SAVE: you are the last save point in a dying MMO \u2014 every hero "
    "who logs out takes a piece of you. Save them before you forget yourself."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    pitch = PITCH.strip()
    if not 1 <= len(pitch) <= 140:
        raise SystemExit(f"pitch is {len(pitch)} chars, must be 1-140")
    if "\n" in pitch:
        raise SystemExit("pitch must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(pitch, encoding="utf-8")
    print(pitch)


if __name__ == "__main__":
    main()
