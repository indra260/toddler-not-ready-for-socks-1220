"""Toddler's One-Line Negotiation — @naakent entry.

Writes exactly one line (gate: 1-120 characters) to /output/entry.txt:
a toddler negotiating bedtime with sincere child time-logic, where
sleeping now would rush tomorrow and its socks.
"""

import os

LINE = "If I sleep now, tomorrow comes too fast and I not ready for socks."


def main() -> None:
    # Gate self-check: one line, 1-120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    # One spoken sentence only: single terminal full stop, no setup line.
    assert LINE.endswith(".") and LINE.count(".") == 1
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
