#!/usr/bin/env python3
"""Name the Robot Band — entry for make.fun bounty
u-motasimfuad-name-the-robot-band-1ffc6a74.

The program writes a single robot band name plus its hit song line to
/output/entry.txt. The text is 1-200 UTF-8 characters, as the bounty
requires.
"""

# The entry: a robot band whose power ballad dies exactly when the
# listener's phone battery does — a joke that lands on first read and
# lands again on the song line.
ENTRY = "The Battery Lows \u2014 their power ballad \u2018I Die at 1%\u2019 ends exactly when your phone does."

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
