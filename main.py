#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes - make.fun entry.

Writes one line, 1-180 chars, to /output/entry.txt: a patch note for
Planet Earth v2.0, in the voice of a dry changelog. The Moon really is
drifting away from Earth at about 3.8 cm a year; the joke is that the
ticket for it has been sitting unassigned since 1969, the year we
first visited it.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-180 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "Known issue: the Moon is drifting 3.8 cm farther from Earth each year; "
    "the ticket dates to 1969 and is still unassigned."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-180")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
