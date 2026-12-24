# Direction 29, depth: does the order book say where the price goes? (2026-12-24)
**Answer so far: a small link, real enough to survive its attack, but no rule passes. No candidate. 12 variants used of 12; nothing after 2024 fetched.**

Data: Binance futures' archive, money waiting within 1 to 5 % of the price, 25 coins, 2023-24, 98.7 % of coin-hours; stamps right to the minute (fetch.py clock).

## The link (measure.md, attack.json; marks written before each)
More buyers' money than usual within 1 % of the price comes before a FALL, mostly of the market as a whole (last moves of 1 h to 28 days and calm taken out; errors from 0):
| ahead | 2023-24 | 2023 | 2024 |
|---|---|---|---|
| 1 h | -0.033 (4.1) | 3.0 | 3.0 |
| 1 day | -0.077 (3.4) | 3.1 | 1.9 |
| 5 days | -0.118 (2.8) | 2.6 | 1.8 |
- 1 day: same sign in 8 quarters of 8, in falling, flat and rising months; 0 of 1,000 random slides as strong.
- Weak: 2024; without the 20 best days 0.9 errors; with one snapshot instead of the hour's average, weak. The market view was added after the first plan (before the data was read).
- Between coins: 5.5 bps a side a day before costs, and 2024 within its error. Within 5 %, and the change over a day: nothing usable.

## The 12 rules (rules.md): none passes (t 2.9, both years, one bar late, Kraken)
| rule | t | Sharpe | 2023 | 2024 | Kraken | at 15 bps | t, market out | falling months, bps a day |
|---|---|---|---|---|---|---|---|---|
| 1 market, 24 h | 0.81 | 0.59 | 0.47 | 0.68 | 0.81 | 0.07 | 1.14 | +8.3 |
| 2 market, 120 h | 1.73 | 1.26 | 1.16 | 1.35 | 1.31 | 1.11 | 2.31 | +10.4 |
| 4 market, 120 h, buys only (best t) | 2.52 | 1.85 | 1.72 | 1.95 | 1.87 | 1.74 | 2.12 | -1.9 |
| 8 market, own moves out, 120 h | 2.32 | 1.75 | 1.18 | 2.11 | 1.80 | 1.55 | 2.25 | +6.3 |
| 9 coins against coins, 24 h | -3.92 | -2.84 | -2.24 | -3.29 | -2.74 | -5.61 | -3.97 | -4.7 |
- 10 of the 12 (all but 9 and 10, coins against coins) are above 0 in both years, on Kraken, and one hour late. Rule 4 is mostly being long in two rising years (link with the market 0.83). Rule 2 is the honest one: no link with the bot (0.01) or with rises, and it earns in falling months; but two years cannot show a Sharpe of 1.3 (its t is 1.73, the mark is 2.9).
- Expected before: 120 h between 0 and 1.2, t under 2. Found a little better, same verdict.

## Why? Three guesses, none holds (why.json)
The guess: a crowd that waits to buy the dip leans against a move not finished. It said: buyers' side weighs more than sellers' (weights -0.21 and +0.16: about the same); stronger after a fall (2024 yes, 2023 the reverse); stronger in agitated hours (no).
So the link has no reason we could confirm: one more cause for care.

## Not measured
- As a condition on the bot's own bets (lighter when the market has more buyers' money than usual): asked by the study session, would be the 13th variant: waits for its word.
- BTC and ETH alone, at their own cost of 5 to 6 bps. Other exchanges' books. More years: the archive starts in 2023, so time alone can settle it (direction 26, `record`).
Files: fetch.py, measure.py (test, read), attack.py, rules.py (test, run), why.py. Data outside git: /root/depth.
