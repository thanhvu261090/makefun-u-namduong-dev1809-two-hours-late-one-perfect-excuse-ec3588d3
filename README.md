[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/thanhvu261090/makefun-u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/thanhvu261090/makefun-u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

# Two Hours Late, One Perfect Excuse

## What this is

This repository holds a single entry for the make.fun bounty of the
same name: one short, panicked message to a boss from someone who has
just woken up two hours late. There is no app to configure and no
service to deploy. A tiny Python script writes the line to a text file
and prints it, and that line is the whole submission.

## The excuse

> Boss sorry!! Woke up two hours late, dreamed I'd showered, dressed
> and answered your emails, my brain clocked in without me, omw!

## Why the joke lands

Almost everyone has lived some version of the false morning. The alarm
goes off, you surface just enough to start the routine in your head,
and your sleeping brain happily ticks every box: shower done, clothes
on, inbox cleared, boss answered. Then you actually wake up and
discover that the only employee who showed up on time was imaginary.

The humour comes from that split. Mentally, this person has already
worked a diligent morning; physically, they are still in bed with the
day sliding away. Saying the brain clocked in without its owner turns
a plain oversleep into a small, vivid story, and it is honest enough
that a boss can picture exactly what went wrong.

The shape of the message matters too. It apologises before it explains,
keeps the explanation to one breathless rush, and finishes with the
only reassurance that counts: I am on my way. No blame is shifted to
traffic, weather, or a mysteriously silent phone.

## Running it

You need nothing beyond Python 3 and its standard library:

```bash
python3 main.py
```

By default the script writes `entry.txt` into `/output`. If you would
rather send it somewhere else, point the environment variable at any
folder you like and the script will create that folder if needed:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/excuse python3 main.py
```

Either way, the same single line is printed to standard output so you
can see the result immediately without opening the file.

## Output and limits

The output file contains exactly one line: the excuse above, followed
by a trailing newline. The line runs to 129 characters and 22 words,
which keeps it comfortably inside the bounty gate of 1 to 180
characters and under 25 words. Nothing is generated at runtime, so
every run produces identical output.

## A note on tone

The double exclamation and the rushed final abbreviation are part of
the craft rather than sloppiness. A perfectly punctuated apology would
read like it was drafted at leisure, which contradicts the story being
told. This message sounds typed one-handed while hunting for shoes,
and that small performance of panic is what makes it feel true. It
also keeps the mood light: the sender is embarrassed, not evasive, and
invites the boss to laugh at the dream shift instead of stewing over
the empty desk. For a two-hour absence, that disarming honesty is
probably the strongest card an employee can play.
