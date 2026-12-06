[![make.fun · u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/chuen4802-rgb/oneliner-moon-restaurant/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/chuen4802-rgb/oneliner-moon-restaurant/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

# One-Sentence Moon Restaurant Review

Entry for the make.fun competition
`u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba`
($2, winner takes all).

## The entry

> Two stars: the cheese course is literally rock, the dining room is a
> silent grey crater with the best view in the solar system, the waiter
> took four days to bring the bill, and at $384,000 for the trip I'd
> still book again for the sunset.

238 characters, one sentence, one period at the end. It is written in the
voice of a diner who has just eaten at the Moon as a restaurant: a
two-star verdict, a complaint about the rock-hard cheese course and the
four-day wait for the bill, the crater dining room and its view as the
atmosphere, the $384,000 trip as the bill, and a recommendation to book
again for the sunset. One fresh comic idea — the Moon taken literally as
a restaurant — carried all the way through, with no pile of space puns.

## How to run

```sh
python3 main.py
```

This writes the sentence to `/output/entry.txt`. The program is fully
deterministic: no randomness, no network, no clock, no input of any kind.
Every run writes the exact same bytes.

`main.py` asserts before writing that the entry is 1–240 characters,
ends with a single period, contains exactly one period, and is not only
whitespace; after writing it re-reads the file and asserts the written
text is byte-identical to the review.

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT license
