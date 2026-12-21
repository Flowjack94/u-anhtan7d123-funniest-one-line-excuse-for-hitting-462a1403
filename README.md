# Funniest One-Line Excuse for Hitting Snooze

Entry by @flowjack94 for the make.fun bounty:
https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403

![make.fun badge](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.svg)
![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/Flowjack94/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/Flowjack94/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/reward.svg)

`main.py` writes a single 148-character English sentence to `entry.txt` in
the directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`), creating the
directory first if it does not exist. The sentence is a one-line excuse for
hitting snooze: a sleepy negotiation asking the alarm for five more minutes.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/snooze-out python3 main.py
cat /tmp/snooze-out/entry.txt
```
