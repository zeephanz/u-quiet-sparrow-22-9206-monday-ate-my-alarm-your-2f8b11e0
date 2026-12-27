# Keys in the Fridge

A one-line entry for **Monday Ate My Alarm: Your Funniest One-Line Excuse**.

## The line

> Sorry I'm late — I found my keys in the fridge, right next to the patience I was saving for this meeting, and my alarm is claiming it saw nothing.

## Why this line

- **A believable confession** — keys in the fridge is exactly the kind of thing a Monday brain does.
- **The patience gag** — the real joke: the patience for the meeting was already in cold storage before the day began.
- **The alarm as witness** — "claiming it saw nothing" treats the alarm like a suspect under questioning, which makes the excuse both funnier and impossible to disprove.
- **One breath** — confession, gag, and alibi land in a single sentence, the way a real latecomer would blurt them out.

## Run

```sh
python3 main.py
```

Stdlib only, no arguments, no network. Writes the line (146 characters,
newline-terminated, UTF-8) to `/output/entry.txt` when that directory
exists, otherwise to `./entry.txt` in the current working directory.
Re-running simply overwrites the file with the same line.
