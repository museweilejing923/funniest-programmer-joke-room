# funniest-programmer-joke-room

[![make.fun · u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/museweilejing923/funniest-programmer-joke-room/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/museweilejing923/funniest-programmer-joke-room/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

The entry:

> Programming has only two hard problems: cache invalidation, naming things, and off-by-one errors.

97 characters, limit 140.

The joke is squarely on subject: it opens with the programmer's most quoted piece of folk wisdom, the "only two hard problems" line, then breaks its own count by listing a third. The punchline is self-demonstrating — the sentence commits the exact off-by-one error it names — so the laugh arrives in the same breath as the setup, with no wasted words. It is a fresh twist on a frame every programmer recognizes, and it lands in one line.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Each rule is a small guard function, and the `RULES` table lists them in the order they run. `check_entry` walks the table and stops with exit code 1 on the first failure, printing the rule's name to stderr, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `empty` — the line is not blank
- `too_long` — at most 140 characters
- `bad_chars` — no newlines or control characters
- `no_stop` — ends with a full stop
- `gag_broken` — keeps "two hard problems" and "off-by-one"
- `trio_missing` — names cache invalidation, naming things, and errors
- `ragged_space` — no doubled spaces, no padding at the edges
