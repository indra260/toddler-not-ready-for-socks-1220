"""Toddler's One-Line Negotiation — @naakent entry, polish wave.

Writes exactly one line (gate: 1-120 characters) to /output/entry.txt.
The negotiator concedes the short story, then reopens the deal on
delivery speed: the long voice.
"""

import os

LINE = "One more story, but the short one — read it in the long voice."


def main() -> None:
    # Gate self-check: one spoken line, 1-120 characters, no padding.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    # One sentence only: the concession and the counter-offer share it,
    # and the twist ("the long voice") lands on the final words.
    assert LINE.endswith(".") and LINE.count(".") == 1
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
