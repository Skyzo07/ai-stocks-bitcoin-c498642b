"""AI Stocks or Bitcoin: One Line, One Year Out.

The call: Bitcoin outperforms AI stocks over the next 12 months, because
AI stocks dilute shareholders, depreciate hardware and compete away their
margins, while Bitcoin does none of those three things.

Writes the single entry line to /output/entry.txt, where the judge reads it.
"""

import os

LINE = (
    "Bitcoin beats AI stocks over the next 12 months: they dilute, "
    "depreciate and compete; it does none of the three — "
    "no management team, no capex treadmill."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
