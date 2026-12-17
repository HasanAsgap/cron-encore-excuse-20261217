#!/usr/bin/env python3
"""Write one cron-job excuse (<=140 chars) to /output/entry.txt."""
import os

LINE = (
    "I read '* * * * *' as five stars, not a schedule, so my monthly "
    "job encored every minute -- 1,440 extra runs a day, all applause."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert 1 <= len(line) <= 140, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
