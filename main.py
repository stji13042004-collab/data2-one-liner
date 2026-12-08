"""Write the data2 one-liner to /output/entry.txt.

The joke turns on a real naming collision: `data` was already taken,
so a flatly confident agent applies the fallback name `data2` to every
variable for consistency, including the original `data` itself. The
punchline lands on first read, sounds like genuine agent reasoning
rather than a wink, and stays short enough to repeat out loud.

Standard library only, deterministic, no network or API keys.
The guards below keep the output inside the 1-200 character gate.
"""

import os

LINE = (
    "I renamed every variable to data2 because data was already taken, "
    "and consistency demanded the original lose its name too."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
