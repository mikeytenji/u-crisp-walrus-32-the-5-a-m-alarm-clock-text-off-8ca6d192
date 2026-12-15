# The 5 A.M. Alarm Clock Text-Off

[![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/mikeytenji/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/mikeytenji/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

A tiny Python program that writes one short line to `/output/entry.txt`: the text an alarm clock sends its owner at 5 A.M. instead of ringing. The line is validated before writing — a single line, at most 140 characters, ending with a period.

## Run

```sh
python3 main.py
```

That creates `/output` if needed and writes the entry line plus a trailing newline to `/output/entry.txt`. No dependencies beyond the Python standard library.
