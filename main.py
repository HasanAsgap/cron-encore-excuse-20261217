import os

LINE = (
    "I read '* * * * *' as five stars, not a schedule — so my monthly job "
    "gave an encore every minute, 43,200 times, and called it applause."
)


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
