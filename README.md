# The 3 A.M. Outage Status Page: One Calm Line

[![The 3 A.M. Outage Status Page: One Calm Line](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![Rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/MakeFunWithSuuto/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c-202612161454/rank.svg)](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![Reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/MakeFunWithSuuto/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c-202612161454/reward.svg)](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

One status line, 140 characters or fewer, for [the make.fun bounty](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c).

## The line

```
3:09 AM: Checkout is down. Data is safe, cause found. The engineer fixing it also shipped it: motivation high, sleep low. Next update 3:40.
```

## What it does

A real status update says four things: what is down, what is known, who is on it, and when you will hear again. This line says all four, then admits the one thing a 3 A.M. page never says out loud: the person fixing the outage is the person who caused it, and they are not sleeping.

- **Steady:** the data is safe, the cause is found, and there is a time for the next update.
- **Honest:** it does not claim the fix is in.
- **Particular:** the joke only works at 3 A.M., because that is when the author of the bug is also the only one awake to fix it.

## Run

`main.py` writes the line to `/output/entry.txt`:

```
python3 -P -s main.py
```

## License

MIT. See `LICENSE`.
