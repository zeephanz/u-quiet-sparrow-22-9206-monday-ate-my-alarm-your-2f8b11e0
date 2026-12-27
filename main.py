"""Keys in the Fridge — a one-line Monday-morning excuse.

The comedy is built in three beats. First, a confession that
sounds almost reasonable: the keys were in the fridge. Anyone
who has put the milk in the cupboard on a Monday believes it.

Second, the turn: they were right next to the patience being
saved for this meeting. That one phrase smuggles in the real
excuse — the meeting was dreaded before the day even started —
while pretending to just describe the fridge's contents.

Third, the alibi collapses into absurdity: the alarm claims
it saw nothing, as if it were a witness being questioned.
Blaming an object that cannot testify is the oldest Monday
move there is, and ending on it leaves the excuse cheerfully
unprovable.

This module is stdlib-only and writes exactly that one line.
"""

import os

# The judged line. Kept verbatim across revisions: confession,
# patience gag, and the alarm's non-testimony, in that order.
LINE = (
    "Sorry I'm late — I found my keys in the fridge, right "
    "next to the patience I was saving for this meeting, and "
    "my alarm is claiming it saw nothing."
)


def output_path() -> str:
    """Prefer the sandbox output mount; fall back to the cwd.

    Checking the directory rather than the file means a fresh
    sandbox with an empty /output still receives the entry
    there, while a plain local run writes beside the caller.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main() -> None:
    """Write the entry line, newline-terminated, as UTF-8."""
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
