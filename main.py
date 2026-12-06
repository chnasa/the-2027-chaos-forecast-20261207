"""The 2027 Chaos Forecast Open -- deterministic one-line forecast.

Writes the winning forecast (a single line, 137 characters) to
/output/entry.txt. No clock, no randomness: the winner is a constant
string, so every run produces byte-identical output.

To swap in the tournament winner, change WINNER below (see variants.md
in the bounty folder for all 16 candidates).
"""

import os

WINNER = "The bakery posts a sign: bread $11.20 a loaf, two per customer. A woman at the back mutters, 'I used to buy six.' The line does not move."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WINNER)


if __name__ == "__main__":
    main()
