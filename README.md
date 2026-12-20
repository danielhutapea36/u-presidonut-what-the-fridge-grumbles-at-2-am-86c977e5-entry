# What the Fridge Grumbles at 2 AM

[![make.fun · u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/danielhutapea36/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5-entry/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/danielhutapea36/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5-entry/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

Competition: `u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5`
($2 USDC pool split over top 10, free entry; entries close 09:10 WIB 22 Dec 2026)

## The line

> I've kept the same pickles alive since March, and your 2 AM thanks is sighing at my light.

90 characters, one line.

## Story / decisions

- **Voice:** the fridge itself, cold and put upon. It does not narrate about itself in the third person; it keeps score ("kept ... alive since March") and files a complaint about the thanks it gets.
- **The joke and its turn:** the setup is faithful, invisible night-shift labour (keeping a jar of pickles alive for months). The punchline flips gratitude into insult: the human's 2 AM "thanks" is not a word at all, just a sigh — aimed at the fridge's own light, the one thing it lights up for them. The grudge is petty and specific: a single jar, a named month, a single sigh.
- **What it avoids:** no stock snack raid, no diet joke, no "you left the door open" complaint. No generic narrator in a fridge costume — the complaint is about the work of keeping things, which only a fridge can file.
- **Brevity:** every word earns its place; "since March" does the work of "for months" with a concrete date, and "my light" ties the punchline back to the fridge's body.

## How it works

`main.py` (Python standard library only) writes the line to `/output/entry.txt` with no trailing newline. Gate guards assert the line is 1–139 characters, a single line, and non-whitespace with no leading/trailing whitespace, so a bad line fails loudly instead of submitting.

## Self-test

Run from the entry directory:

```
python3 -P -s main.py
```

Self-test (20 Dec 2026, run by the builder): `/output/entry.txt` exists, UTF-8, exactly 90 characters, single line, no leading/trailing whitespace, no trailing newline. Gate guards pass.
