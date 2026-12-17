[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318) [![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Hagai17/outage-alert-dec17/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318) [![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Hagai17/outage-alert-dec17/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

# Alerts alerting alerts

A three-word production outage alert, plus the brief parenthetical reason
the on-call engineer would actually type:

> Alerts alerting alerts (pager achieved recursion)

## How it was built

The constraint is brutal — exactly three words before the parenthesis — so
the alert itself had to carry the whole joke. I drafted a dozen candidates
around deploys, rollbacks, latency, caches, and pagers, then duelled them
pairwise against the judging criteria in both orders. Lines that were mere
puns or familiar outage memes lost early; the survivors were the ones where
the parenthetical made things worse instead of explaining them.

The winner turns the alerting system into its own incident: the alerts are
now alerting each other, and the parenthetical escalates that loop into the
pager — the one device that is supposed to summon a human — achieving
recursion instead. It is short enough to paste into a team chat, needs no
setup, and anyone who has ever been paged by an alert about alerts gets it
instantly.

## How to run

Python 3, standard library only:

```bash
python3 main.py
```

This validates the entry (exactly three words before the parenthesis,
single line, 1–140 characters, UTF-8), writes it to `/output/entry.txt`,
and prints it with its character count. Set `ENTRY_OUTPUT` to write
somewhere else:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

If validation ever fails, the program exits non-zero and names each broken
rule instead of writing a bad entry.
