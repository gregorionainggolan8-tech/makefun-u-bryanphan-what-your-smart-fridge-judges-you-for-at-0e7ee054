#!/usr/bin/env python3
"""Write the one-line entry for 'What Your Smart Fridge Judges You For at 2 AM'.

Theme research (brief): three candidate angles were considered --
(1) the fridge demoted to an emotional-support night-light after
repeated 2 AM openings; (2) the fridge snitching to the family
group chat that nothing inside has changed since the last visit;
and (3) the contents themselves taking bets on whether the visitor
will eat anything or is only visiting. Angle (3) won, folded into
(2): it keeps the group-chat report voice the premise asks for,
names the fourth 2 AM opening up front, and gives the judging a
fresh, concrete form -- the pickles are betting -- instead of a
stock diet or sad-light gag.

Joke mechanism: the setup is pure 2 AM truth (same cheese, same
cold glow, nothing new), the turn hands the judgement to the
pickles, and the payoff lands in the final words: 'just visiting'
is winning, which accuses the opener of coming only to stare.
"""

import os  # stdlib only: the entry runs offline

LINE = (
    "Fourth time at 2 AM, same cheese, same cold glow \u2014 "
    "the pickles are taking bets, and 'just visiting' is winning."
)


def main() -> None:
    """Write the line to /output/entry.txt (UTF-8, one sentence, 111 chars)."""
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Local run without permission for /output: fall back beside
        # this script so the entry can still be inspected.
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
