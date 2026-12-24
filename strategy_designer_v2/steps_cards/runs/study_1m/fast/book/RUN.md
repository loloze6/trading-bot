# Dig 5, `book`: inside the order book's link (2026-12-24)
Data: Binance futures' archive, every row of the money waiting within 0.2 to 5 % of the price, 25 coins, 2023-01 to 2026-08. Observed years: they prove nothing alone (rule 19).

**In short: from 2023 to the autumn of 2025, unusual buyers' money near the price came before a fall of the market; in 2026 it does not. What comes BEFORE the signal is the same in all four years; what comes AFTER changed. Why it worked is still not known. No rule.**

## First, the data: Binance's archive has two faults in 2025 (new)
| when | what | coins |
|---|---|---|
| 2025-04-16 12:00 to 2025-05-19 11:00 | the same row repeated for 33 days | all 25 |
| 2025-10-10 02:00 to 10-15 13:00; 08-25/26, 08-29, 10-30 for some hours | one side of the book nearly empty | half of them or more |
2.5 to 5 % of the hours are now left empty (`common.py`, a rule on the rows alone, no price). Anyone who read 2025 from this archive read these too (dig `rise`'s table, A2, A13, `market_signals.csv.gz` column `book`).
What it changes: link of 2025 at 120 h, +0.033 as archived, -0.071 repaired; at 24 h -0.069 and -0.074.

## Rule 2 of direction 29, said once (frozen.json; repaired: frozen_clean.json)
| | 2023 | 2024 | 2025 | 2026 to August | 2025-26 |
|---|---|---|---|---|---|
| Sharpe, archive as it is (THE reading) | 1.12 | 1.35 | -1.00 | -2.86 | **-1.55** (t -2.0) |
| Sharpe, faults out (a repair made after) | 1.12 | 1.35 | +0.29 | -2.84 | -0.90 |
| net bps a dollar traded x the account traded a day (as it is) | 38 x 0.10 | 60 x 0.10 | -56 x 0.09 | -99 x 0.10 | -74 x 0.10 |
SUNK as a rule by the mark written before, both ways. It was no longer blind: `rise` had read the link of those years first.

## Does it hang on a detail? Yes, two (definitions_2024.md, definitions_2026.md; 108 versions)
- Every coin must weigh the same: weighted by money (BTC and ETH mostly), 2024 gives +0.013 in place of -0.084. It lives in the smaller coins' books.
- In 2024 it needs the hour's average: a snapshot gives -0.034.
- Share of the 108 versions under 0 at 24 h, 2023 to 2026: 100, 63, 94, 7 %.
- Errors counted by sliding the signal are larger than those I gave first: 2.3, 2.0, 2.4 and 0.6 by year.

## What was seen (observe.md, when.json, change.md; faults out; link at 24 h, errors)
| question | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| within 1 % | -0.094 (3.0) | -0.084 (2.5) | -0.074 (1.6) | +0.025 (0.7) |
| from 2 to 5 % away, alone | +0.017 (0.3) | -0.049 (1.4) | -0.027 (0.6) | +0.081 (2.4) |
| buyers' money, sellers' known | -0.114 (3.7) | -0.061 (2.0) | -0.112 (1.9) | +0.040 (1.1) |
| sellers' money, buyers' known | +0.090 (3.0) | +0.018 (0.6) | +0.078 (1.1) | -0.002 (0.1) |
| the price 12 h before the most buyers' money, against then (bps) | +47 | +69 | +140 | +82 |
| the price 5 days after | -161 | -161 | -93 | +70 |
| the price 5 days after the least buyers' money | +64 | +223 | +15 | -224 |
- **Before the price or after it?** Both. Buyers' money piles up while the market falls, 50 to 140 bps in the last 12 hours: people waiting to buy the dip. That is the same every year. Until 2025 the fall then went on for days; in 2026 it came back.
- **Which side:** the buyers' money says it in the three years; the sellers' the reverse way, sure only in 2023.
- **Where:** near the price. Within 2 % says as much as within 1 %; beyond 2 % alone, nothing to 2025.
- **A cause that takes it away? None found.** Hurried buying, funding, the size of the swing, each or all known: the link stays (-0.091, -0.082, -0.071 with all known on 2023, 2024, 2025). The crowd's side, large accounts, open contracts and funding together take about a third of it in 2023 (-0.097 to -0.059), little after. It resembles none of dig `rise`'s 20 signals (0.17 at most by year).
- **When:** no hour, no kind of day, no weather keeps the same strength in all three years; each cell is within the errors of the others. Nothing to select on.
- **The few days that carry it are the largest moves, nothing more:** 15 of the 20 best are in the tenth of days that moved most, 10 falls and 10 rises. The signal is not right more often there: 48, 57, 40 % of the largest days (2023 to 2025), about 50 to 52 % of the others. It is a small edge paid on a few days, so 20 days can always undo it.
- **Count:** 78 cells of 195 beyond 2 errors; random slides give 22, 56 at the most of 40: there is something in the table, but many cells say the same thing.

## What changed, and when (change.md, when.json)
- **The link by quarter:** at or under 0 in 11 quarters of 12 from 2023 to 2025 (-0.02 to -0.14; the exception, 2025 Q2, is the quarter with the frozen month), then -0.02, +0.08, +0.01 in 2026. Best cut: 2025-10-18, a week after the crash of 10 October. Luck cuts as strongly 28 times in 100: **a date to remember, not a proven one.**
- **The other signals stopped earlier:** dig rise's 20 and mine, each with the sign it had in 2023: average link +0.046, -0.005, +0.058, +0.085 in the quarters of 2024 (luck: 0.04 to 0.06 at the top), then +0.005, +0.004, +0.017, 0.000, +0.002, -0.027, +0.026. Nothing in any of the 7 quarters from January 2025. So not one date for all: the others at the turn of 2025, the book in the autumn or winter of 2025.
- **The books themselves** (middle of 21 coins): as deep in dollars (2.2 to 4.9 M USD within 1 %, no trend), but deeper for what trades (1.5 to 2.3 % of a day's trade in early 2023-24, 3.6 % in 2026 Q3). From the end of December 2025 the near money thins: 35 % of the money within 5 % was within 1 %, then 29 %, 25 % by the summer. Coins' books move less together (0.15 to 0.20, then 0.10). The tie with the last hour's move is weaker (-0.23, then -0.15).
- So in 2026 the orders near the price are fewer beside the far ones and less alike from coin to coin. Same season as the end of the link. **That one caused the other is a guess.**

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| Buyers' money piles up near the price DURING a fall, every year alike | price 47 to 140 bps higher 12 h before the most buyers' money | 2023-26, 25 coins | people wait to buy the dip (guess) | - | a clean sign that dip buyers are waiting | `book/observe.md` |
| What follows changed: the fall went on for days, in 2026 it came back | 5 days after: -161, -161, -93, +70 bps; link at 24 h -0.094, -0.084, -0.074, +0.025 | same | unknown; five causes tried, none takes it away | 2026 | no bet; a sign of whether dips are bought or sold on | `book/observe.md` |
| Signals of the common move stopped in January 2025, the book's nine months later | average of 21 signals: 0.046 in 2024, 0.004 since; the book's best cut 2025-10-18, luck does as well 28 times in 100 | 2024-26 | unknown | dates not proven | a rule on the common move must show itself after 2025-01 | `book/change.md` |
| In 2026 the money near the price is thinner beside the far money | within 1 %, of that within 5 %: 35 to 25 % | 21 coins | unknown | Binance only | cost of large orders: look again at 2026 | `book/change.md` |
| After a fall of 5 % in 5 days, the next 5 to 10 days are the year's, not the dip's | the dip's part -72 and -40 bps (1.0 and 0.4 errors); years follow their own average at 0.69 and 0.83; same after a rise | 2018-26, 167 events, our coins | the common drift | nine years, nine cases | no rule on "buy the dip" or "sell the dip" at this size | `book/dips.md` |
| The two exchanges' books lean each their own way | link -0.02 (-0.17 to 0.13), 117 moments; coin by coin 0.01 | 2023-24, 25 coins, Kraken rebuilt at 0.83 of the live book | each place has its own makers (guess) | a single instant of Kraken against Binance's hour | a signal from a book is that exchange's only | `depth/kraken_a.json` |
| Binance's book archive is frozen 2025-04-16 to 05-19 and broken 2025-10-10 to 10-15 | all coins; 82 % of coins | Binance | its recorder | - | leave these hours out | `book/faults.md` |

**Kraken's own book says nothing of the kind** (depth/kraken_a.json): on 117 moments of 2023-24 the two exchanges' signals have a link of -0.02 (0.5 needed). Who waits near the price is a matter of the exchange.

## Is it the dip or the calendar? The calendar (dips.md, one look, prices alone, 2018-01 to 2026-08)
167 times the average coin lost 5 % or more in 5 days (one vote an event, 10 days apart).
| next | after the dip, bps | of which the dip's own part (the year's average out) | errors | years of 9 where that part is above 0 | the years' after-dip gains follow the years' averages |
|---|---|---|---|---|---|
| 5 days | -34 | -72 | 1.0 | 2 | 0.69 |
| 10 days | +38 | -40 | 0.4 | 4 | 0.83 |
- After a rise of 5 %: the same (-31 and -46 bps, 0.4 errors; 0.58 and 0.95). What follows is the year's drift, whatever came just before.
- **2026: buyers of a 5 % dip were NOT right again:** -68 bps at 5 days, -258 at 10 (14 events). The +70 after the most buyers' money is a smaller fall, of half a day, seen in 8 months: not to be read as "dips come back in 2026".
- Known beforehand, bitcoin up or down over 30 days: +134 (108) and -142 (100) at 5 days, +156 (167) and -39 (129) at 10: the right way, within the errors.
- By bitcoin's own month the gap is large (10 days: +878 when it ends over +5 %, -474 under -5 %), but that month contains the days being read: it says the month is everything, not that it can be known.
- Limits: nine years are nine cases; our coins are those alive in 2026.

**Next question it opens:** none of its own. It joins F4: only the kind of period counts, and nobody has a sign of it beforehand.
Not looked at: single coins' books; orders placed and withdrawn (30 seconds apart is the finest here); other exchanges' archives; round prices.
Scripts: fetch.py, common.py, frozen.py (same, read, clean), definitions.py, observe.py, change.py, when.py. Data outside git: /root/book.
