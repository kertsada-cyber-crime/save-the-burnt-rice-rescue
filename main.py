"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three short steps (English, 240 characters) to
/output/entry.txt, rescuing the edible top layer of a scorched pot
of rice. Standard library only; deterministic output.
"""

import os

ENTRY = (
    "1. Take the pot off the heat \u2014 do not stir. "
    "2. Lay a slice of white bread on the rice, lid on, rest 10 minutes "
    "to soak up the burnt smell. "
    "3. Gently spoon the top rice into a clean bowl, leaving the scorched "
    "layer behind; fluff with a fork."
)


def main():
    # Gate in RULES.txt: entry.txt must be 1-280 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 280, "entry out of gate: %d chars" % len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
