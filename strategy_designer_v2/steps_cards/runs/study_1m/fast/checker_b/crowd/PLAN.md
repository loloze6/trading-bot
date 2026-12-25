# Checker B: `pair_crowd_120` rebuilt on 2022-2024 (written 2026-12-25 before any fetch, any number and before opening the author's code)

Read so far: the text of `positions/RUN.md` (commit 70a2d64d349), its results included, and rule 18. NOT read: `pairs.py`, `universe.py`, `stands.py`, `fetch_*.py`. They are opened only after my number is out, to explain a difference.
**No day after 2024-12-31 is fetched. ICP, CVX, QNT, MANA are not fetched.**

## The rule, as I read the text (ONE primary form; it decides)
| Point | My choice |
|---|---|
| Coins | Binance USDT perpetuals on file, dead ones in; not coins, so out: indices (BTCDOM, DEFI, FOOTBALL, BLUEBIRD) and stablecoins; the 4 final coins out |
| List | each day 00:00 UTC, the 25 with most dollars traded over the 30 full days before; all 30 days needed (so listed 30 days at least) |
| Files | monthly, and the daily file for every day a monthly file lacks; days still missing are counted and named |
| Figure | share of all accounts long = ratio / (1 + ratio), last 5-minute row stamped 10 to 70 minutes before the hour |
| z | (share - mean of its last 720 hours) / their standard deviation, 480 hours at least |
| Sides | each hour, among the listed coins with a z (9 at least): long the lowest third, short the highest third (n // 3), half the money on each side, equal in each third |
| Position | mean of the last 120 hours' sides, an hour without a rank counting as nothing; a coin off the list runs out |
| Gain | hour's position x next hour's close-to-close return on Binance's perpetual; less 9.5 bps x change of position; less funding paid at its hour |
| A coin that ends | sold at its last traded price, cost charged |
| Prices one could trade | an hour whose high is over 1.25 times its low: every trade of that hour, those that keep the position's size included, is made at that hour's average traded price (dollars / coins), not at its open, cost charged |
| Exchanges of tokens | `later/exchanges.py`'s list (BNX 2023-02-22), and my own stop on any return over 1.25 times after missing hours |
| t | mean / standard deviation of the 1,096 daily sums x square root of 1,096 |

## Marks, as they were written (all needed)
1. t 2.9 or more. 2. Above 0 one hour late. 3. Above 0 in each of 2022, 2023, 2024. 4. On our 25 coins, Kraken's prices (`fast.py`): Sharpe 0.5 or more. 5. Ordinary coins only (price's own 30-day z under 1 either way, 9 at least): Sharpe above 0.
6. (the study session) The figure was available live at the hour it is used.

## Shown, deciding nothing
Without the tradable-price line (the author's way); without LUNA; without 12 May 2022; double cost; the trades that keep positions equal charged; 80 and 160 hours; the figure read one hour later; without its 20 best days; months when the coins fell / rose; the equal readings of the open points (share or log ratio, list of 20 and 30, z over 20 and 40 days): the share of them at t 2.9 or more; gain a dollar x share traded a day; link with the bot.

## Expected
My t between 2.5 and 3.1; more likely under 2.9 than over (about 60 to 40), as the author's margin is 0.03, LUNA's day alone gives 0.08 and it is traded worse here. Marks 2 to 5 met, mark 5 by little.
**If the t is under 2.9: closed, whatever the other lines say. If over: goes on, whatever the author or I think.**
