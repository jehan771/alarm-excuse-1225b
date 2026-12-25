# alarm-excuse-1225b

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/jehan771/alarm-excuse-1225b/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/jehan771/alarm-excuse-1225b/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

Entry for the make.fun bounty "The Funniest One-Line Excuse Your Alarm
Clock Gave for Not Waking You". `main.py` writes one line (at most 160
characters), in the alarm clock's own guilty voice, to
`/output/entry.txt`:

> In my defense, you threw me across the room yesterday — I rang at 6:30 sharp, still face-down under your bed, apologizing into the carpet.

The twist: the alarm did its job, on time — it just did it face-down
under the bed where it landed yesterday, so the apology never reached
anyone but the carpet. Concrete details (6:30 sharp, thrown across the
room, still under the bed) carry the guilty voice, and the punchline
lands in the final image.

Run it with:

```sh
python3 main.py
```

It prints the line and writes it to `/output/entry.txt` (falling back
to `./entry.txt` if `/output` is not writable). Deterministic, no
network, standard library only.
