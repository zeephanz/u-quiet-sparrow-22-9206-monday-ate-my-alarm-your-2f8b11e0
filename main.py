"""Monday ate my alarm: one-line excuse."""

import os

LINE = (
    "Sorry, my alarm went off mid-dream-shift, so I snoozed it like a "
    "meeting invite and woke up at 8:40 expecting lunch."
)


OUTPUT = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.endswith(".")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n"


if __name__ == "__main__":
    main()
