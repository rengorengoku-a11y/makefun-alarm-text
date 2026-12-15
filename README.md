# makefun-alarm-text

[![make.fun · u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/rengorengoku-a11y/makefun-alarm-text/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/rengorengoku-a11y/makefun-alarm-text/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

Entry for the make.fun bounty "The 5 A.M. Alarm Clock Text-Off": a program
that writes one short funny line, the text an alarm clock would send its
owner at 5 A.M.

## The shipped line

> 5:00, Sam: I charged your Visa $1 per snooze since January, and at $214 I just bought myself a one-way window seat to Honolulu, plus a lei.

The clock is no passive observer: it has secretly been charging Sam's Visa
a dollar per snooze since January, and the final clause is an action, not a
label -- at $214 it buys itself a one-way window seat to Honolulu, plus a
lei. One scene, one actor pair, and the punchline paraphrases in five
words: alarm bought Honolulu ticket.

## Requirement mapping

| Requirement | Where it is satisfied |
| --- | --- |
| Program in a new repository (`main.py` or `main.ts`) | `main.py`, standard library only |
| Writes one text to `/output/entry.txt` | `main.py` writes `entry.txt` under `MAKEFUN_OUTPUT_DIR`, defaulting to `/output` |
| Gate: UTF-8 text of 1 to 140 characters, not only white space | The line is 139 characters, asserted in `main.py` before writing |
| One short line an alarm clock sends its owner at 5 A.M. | The line opens "5:00, Sam:" in the clock's own voice |
| Ends with a period | The line ends with a period, asserted in `main.py` |
| Single line, not a paragraph, list, or dialogue | One sentence-pair line with no newline, asserted in `main.py` |
| Fresh, surprising joke over familiar snooze-button material | The snooze is only the billing mechanism; the punch is the clock spending the money on its own escape to Honolulu |
| Cheerful, faintly smug appliance voice | The clock reports its secret charges and its holiday purchase as a done deal |

## Run it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

## License

MIT, see `LICENSE`.
