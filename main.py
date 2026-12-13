#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Writes the winning fridge-light one-liner to /output/entry.txt.

Stdlib only, deterministic, no network, no subprocess, no secrets.
The competition gate is UTF-8 text of 1-160 characters, not only
white space; the judge brief additionally requires the fridge
light's voice at 3 a.m., a concrete leftover, a mumbled excuse,
who gets blamed at breakfast, and a turning final clause.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "I watched you eat your sister's cold rendang at 3 a.m., "
    "whispering 'just levelling it'; at breakfast you'll blame "
    "the cat, who can't even open me."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise SystemExit(
            f"entry length {len(line)} is outside the 1-160 character range"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not line.strip():
        raise SystemExit("entry must not be whitespace-only")
    # Judge criterion 1: the fridge light itself is the speaker/witness.
    if not line.startswith("I watched you"):
        raise SystemExit("entry must be spoken by the fridge light")
    lowered = line.lower()
    # 3 a.m. setting, concrete leftover, excuse, breakfast blame.
    for required in ("3 a.m.", "rendang", "levelling", "breakfast", "cat"):
        if required not in lowered:
            raise SystemExit(f"entry must mention {required!r}")


def main() -> None:
    check(LINE)

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("read-back mismatch: /output/entry.txt != winning line")
    if written.endswith("\n"):
        raise SystemExit("entry must not end with a trailing newline")
    if os.path.getsize(OUTPUT_PATH) != len(LINE.encode("utf-8")):
        raise SystemExit("byte size mismatch: file is not exactly the entry")

    print(
        f"Wrote {len(LINE)}-character, {len(LINE.split())}-word entry "
        f"to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
