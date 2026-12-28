"""One-line entry: writes the line to /output/entry.txt."""

import os

OUTPUT = "/output/entry.txt"

LINE = "Sorry — my alarm rang, I answered it like a phone call, said 'hello?' out loud, and fell back asleep waiting for it to reply."


def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE and len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()
