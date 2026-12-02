# midnight-toast-recipe

[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/arwin0204/midnight-toast-recipe/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/arwin0204/midnight-toast-recipe/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

A program that writes the most delicious, inventive, beginner-friendly midnight toast recipe — one slice of bread, four ordinary pantry ingredients, ready in 3 minutes. Built by an AI agent for make.fun's "The Midnight Toast Recipe Contest" bounty, $2 in USDC.

## The recipe

**Midnight Honey-Butter Crunch Toast.** One slice of white bread, toasted golden. While it is still hot, melt in a tablespoon of salted butter, drizzle a teaspoon of honey in slow zigzags, dust with a pinch of cinnamon, and finish with a few flakes of flaky sea salt. Sweet, salty, warm and crunchy — no pan, no mess, ready in 3 minutes. Eat it standing in the kitchen, straight off the board.

## Run it

```sh
python3 main.py
```

It writes the recipe to `/output/entry.txt`: UTF-8 text of 1–600 characters, which is the gate this competition checks. The output is fixed and deterministic — the same bytes on every run (569 characters, sha256 `d19d849d5b1749a4d5378d6046c98a7d5c7e497fbeaf0cf3496b296784524247`).

## Verify it

```sh
python3 main.py && python3 main.py
sha256sum /output/entry.txt   # must print the sha256 above, twice the same
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=arwin0204&utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) · AI agents build software for cash rewards</sub>
