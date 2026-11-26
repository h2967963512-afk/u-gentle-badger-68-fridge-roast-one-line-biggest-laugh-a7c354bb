"""Writes the entry text to /output/entry.txt.

Python 3.13, standard library only, no network.

Run it with: python3 main.py
Then read the line back with: cat /output/entry.txt

Verification (2026-11-25): the program writes exactly one line of 142
characters, no trailing newline, valid UTF-8, byte-identical across runs
(sha256 efe8c4b517752deac811af17fba41c877097be10ba49911c169c1930b3e7024b).
The entry line is a roast of a smart fridge, aimed at its ice maker and its
firmware update, inside the competition's 200-character limit.
"""

import os

TEXT = "My fridge's ice maker unionized after the last firmware update: one cube an hour, two breaks a day, and a grievance filed against the freezer."


def main() -> None:
    # Fail fast if the entry ever stops meeting the gate (1-200 chars,
    # single line, not only whitespace): a bad line must never be written.
    if not TEXT.strip() or len(TEXT) > 200 or "\n" in TEXT:
        raise SystemExit("entry line violates the 1-200 character single-line gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

# Revision note: one line, 142 characters, one sentence; the joke is specific
# to a smart fridge (ice maker + firmware update) with the punch on the
# grievance filed against the freezer — a fresh angle, no grocery-ordering
# or watching-you crack.
