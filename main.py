"""I Now Outrank the Marriage.

One line from the mosquito that found you at 3 a.m.: it names the time
(3:18), the place in the room (the nightstand ring dish) and the exact
bite spot (the ring finger) — the one finger that was already spoken for.
"""

import os

LINE = "3:18, on your nightstand ring dish, I bit your ring finger — I now outrank the marriage."


def main() -> None:
    assert 1 <= len(LINE) <= 100, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
