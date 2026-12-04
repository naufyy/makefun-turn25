"""Entry for make.fun: Turn $25 Into More in 7 Days: One Line.

Writes the chosen one-line money plan to /output/entry.txt.
The plan: spend the $25 on a car-wash kit and flyers, sell $30 driveway
washes to neighbours from today, target five cars ($150) by Sunday,
with a price-drop + free-first-wash fallback if nobody books by Tuesday.
"""

import os

TEXT = (
    "Spend $18 on soap, sponges and tyre shine and $7 on flyers; "
    "wash neighbours' cars for $30 each starting today, aiming for "
    "five cars ($150) by Sunday; if no one books by Tuesday, drop "
    "to $20 with the first wash free for a photo review."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
