"""Toddler's One-Line Negotiation — entry by @naakent.

Writes one line to /output/entry.txt. The toddler's counter-offer:
if the story runs backwards, bedtime must be getting further away.
"""

import os

LINE = "Read the book backwards so bedtime gets further away."


def main() -> None:
    # Gate self-check: UTF-8 text of 1-120 characters, truly one line.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    # One spoken sentence; the twist ("further away") ends the line,
    # with no second line and no padding after the joke lands.
    assert LINE.endswith(".") and LINE.count(".") == 1
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
