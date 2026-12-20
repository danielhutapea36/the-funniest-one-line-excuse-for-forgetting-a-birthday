#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday.

Writes one line to /output/entry.txt: the funniest excuse for
forgetting a birthday. The joke is human and simple: the reminder
was set, and then a reminder to ignore the reminders was set too.
"""

import os

LINE = (
    "I set a reminder for your birthday and then I set a reminder "
    "to ignore my reminders"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must not have leading/trailing space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
