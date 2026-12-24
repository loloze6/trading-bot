# Direction 29, depth: does the order book say where the price goes? (2026-12-24)
**Closed: a small link in 2023-24 on Binance only, no rule passes, rule 2 sunk on 2025-26 (`../book/`). 13 variants.**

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

## On the bot's own bets, variant 13 (on_the_bot.json, on_the_bot_attack.json): passed by a hair, fell to its attack
Purchases lighter and sales heavier when buyers' money is unusual: Sharpe 2.34 to 2.44 (+0.104, 0.10 needed), then above 0 in 92 redraws of 100 (95 needed) and in 4 quarters of 8 (5 needed); without its 20 best days -0.087. Nothing to propose. 13 variants used.

## Does Kraken Futures' own book say the same? No (kraken_tool.json, kraken_a.json)
- The past book can be rebuilt with 60 minutes of order events each way: 0.83 with 150 live books (0.8 needed; 1 minute 0.50, 15 minutes 0.73).
- 60 days drawn in 2023-24, 117 moments, 2,691 books: link of the coins' average on the two exchanges **-0.02** (likely -0.17 to 0.13; 0.5 needed); coin by coin 0.01. Times agree (15 books: price within 28 bps of Binance's at that minute). Binance's side falls after a rise of the last hour (-0.15), Kraken's does not (0.00).
- So who waits near the price is a matter of the exchange, not of the coin: a signal read in one book is not in the other. Rule 2 cannot be tried on Kraken's 2022; step (B) dropped.
- 2 of the 2,739 books never came and 46 in all could not be used.

**What followed, 2025-26 and the inside of the link: `../book/RUN.md`.** Rule 2 sunk there. The errors above are flattering: by sliding the signal, 2.3 (2023) and 2.0 (2024).
Files: fetch.py, measure.py (test, read), attack.py, rules.py (test, run), why.py, on_the_bot.py, on_the_bot_attack.py, kraken_tool.py, kraken_a.py. Data outside git: /root/depth.
