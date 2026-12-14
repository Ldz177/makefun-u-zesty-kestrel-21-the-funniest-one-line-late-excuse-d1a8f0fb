#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt."""

import os

# Final pick after a 28-candidate tournament: a concrete detail
# (three flights) and the reversal saved for the last word —
# it was not even the couch owners' building.
ENTRY = "Sorry I'm late — I helped carry a couch up three flights before realizing it wasn't even their building."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
