"""Funniest One-Line Excuse for Being Late — entry for make.fun.

Writes the one-line excuse to /output/entry.txt, exactly as the
competition kit requires. Standard library only, no network.
"""

import os

TEXT = "Sorry I'm late: my rice cooker finished, beeped, then held a small ceremony where I had to applaud the rice before anyone was allowed to leave the kitchen."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
