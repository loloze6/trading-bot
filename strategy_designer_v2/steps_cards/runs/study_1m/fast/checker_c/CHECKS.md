# Checker C: `limits_k4_half` and `twins_opening` (2026-12-24, days to 2021-12-31 only)

Own download (`c_fetch.py`, `c_btc.py`), own simulator (`c_limits.py`), own cases (`c_twins.py`); `fast.py`, `sim.py`, `book.py` not imported.
Each candidate was rebuilt from the words first; the authors' code was opened after. All outputs: `tables/`.

## 1. `limits_k4_half`: HOLDS
t after costs, a tick / 20 bps beyond. Mine 6.73 / 4.94, claimed 6.69 / 4.63. One hour late 6.46 / 4.59 (an order already above the market buys at the market), claimed 5.97 / 4.00.
| Doubt | Answer | Numbers |
|---|---|---|
| The exit's fill | HOLDS | no target at all 4.83 / 4.33; time exits at the minute's low 6.21 / 4.37; never in the minute of the entry |
| How far beyond | LIMIT | 30 bps 3.99, 50 bps 2.96, 100 bps 0.56 |
| Gaps, stopped exchange | HOLDS | filled at the order's price, never better; without fills near missing minutes 6.73 / 4.95 |
| Several orders on a coin | HOLDS, weaker | one at a time 5.69 / 3.85 |
| Other coins, dead ones | HOLDS | 246 others 6.10 / 4.25 sharing the money over all listed, 4.75 / 3.08 only over those with 1 M USD a day; 7 coins ended before 2022: 2.40 / 1.61 |
| 25 most traded at the time | HOLDS | Sharpe 3.36 / 2.50, late 3.21 / 2.33 |
| 10 best days | HOLDS | without them 6.50 / 4.10 |
| Neighbours | HOLD | weakest: k 3, 5.92 / 2.72 |
| Hour starting 15, 30, 45 min later; double cost | HOLDS | at least 6.34 / 4.31; 6.29 / 4.50 |
| Account stop at a 20 % fall | never reached at the natural size (-12.8 / -13.5 %) | bets doubled: stopped 2020-03-13 |

Not tested: Kraken's fills and outages in a crash. `limits/final.py` asks Kraken's side only for Sharpe above 0, not late: rule 16 asks 0.5 on both sources and both earning late.

## 2. `twins_opening`: BROKEN
The words said USDT pairs. The code also takes coins that had no USDT pair yet, priced by their BTC pair x BTCUSDT: 31 % of the bets, 74 % in 2018.
| Bets | t | Sharpe | 15 min late: t, Sharpe |
|---|---|---|---|
| Claimed | 6.44 | 3.19 | 3.70, 1.83 |
| Mine, the code's list | 7.74 | 3.83 | 4.62, 2.29 |
| Of them, on BTC pairs | 6.00 | 2.97 | 4.26, 2.11 |
| Of them, on USDT pairs | 4.93 | 2.44 | 2.37, 1.17 |
| Only USDT pairs from the list on | 2.69 | 1.33 | 0.45, 0.22 |
| Coins with a Binance perpetual then | 2.71 | 1.34 | 0.46, 0.23 |
| Longs only | 3.29 | 1.63 | 1.56, 0.77 |
See `tables/twins_*.txt` for the other doubts.

## Notes
- My mistake: the first run of the fetch did not leave out the four final coins and downloaded the minutes to 2021 of CVX, ICP, MANA. The files were deleted before any script opened them; `c_fetch.py` now leaves the four out. The funding file still holds their rates to 2021 (875 rows), used by no result.
- "Perpetual then" = Binance's first funding rate on file; that archive starts 2020-01, so the last months of 2019 count as having none.
- `twins`: mine has a higher t than the claim on the same list; the remaining difference was not traced.

## 3. `twins_opening`, what the coins really cost (asked by the study session after the verdict; `c_cost.py`)
A side = 5 bps of fee + half the coin's own spread (from its minutes around its signals) + the push of our order (the swing of the next 15 minutes x root(order / USD traded in them)); a BTC pair pays a second leg.
"Strict": the larger of two spread measures, all hours pooled, full push. "Kind", added after the first reading because a few violent hours set some coins' spread (BNB 20 bps): the spread of the usual hour, half the push.
| t after costs (Sharpe) | 9.5 for all | Kind, 500 USD | Kind, 2,000 | Strict, 500 | Strict, 2,000 | A side at 2,000, median: kind / strict |
|---|---|---|---|---|---|---|
| 50 most traded | 7.57 (3.74) | 3.71 (1.84) | 1.32 (0.65) | 0.45 (0.22) | -4.12 (-2.04) | 18 / 26 bps |
| Ranks 51 to 100 | 4.91 (2.43) | -1.22 (-0.61) | -4.17 (-2.06) | -4.94 (-2.44) | -9.09 (-4.49) | 37 / 56 |
| 25 most traded at the time | 3.44 (1.70) | 2.48 (1.23) | 1.62 (0.80) | 1.19 (0.59) | -0.52 (-0.26) | 11 / 16 |
| Our 20 | 1.96 (0.97) | 2.01 (1.00) | 1.65 (0.81) | 1.51 (0.75) | 0.77 (0.38) | 9 / 11 |
Coin by coin: `tables/cost_*.csv` (many coins have few bets). My list is the first version of the rule, before the author's correction of the last hour of a month. No order book of those years exists here: the spread and the push are estimates.

## 4. Direction 2's trees on "the 25 most traded of each day": dollar pairs and perpetuals (`c_learn.py`): HOLDS on this doubt
Their code run again unchanged gives their published table exactly; the money is counted by my own code on my own hourly closes. All 100 coins ever on the list are real USDT pairs.
A Binance perpetual existed for 85 (2020) and 95 (2021) of 100 coin-hours on the list; none on file for 2018 and 2019 (the archive starts 2020-01): 100 of 100 shorts of those two years could not be had there.
| | Sharpe (t) | One hour late | 15 bps | 20 bps |
|---|---|---|---|---|
| Claimed, 2018-04 on | 4.82 (9.35) | 2.79 | 3.27 | 1.84 |
| Mine, the same | 4.80 (9.31) | 2.77 | 3.25 | 1.82 |
| All the list, 2020 and 2021 | 5.04 (7.13) | 2.22 | 3.57 | 2.21 |
| With a perpetual then, 2020 and 2021 | 5.12 (7.25) | 2.14 | 3.67 | 2.34 |
| Longs all, shorts only with a perpetual, 2018-04 on | 4.30 (8.34) | 2.25 | 3.01 | 1.80 |
| With a perpetual, longs / shorts, 2020 and 2021 | 5.09 / 2.07 | 2.49 / 0.33 | 3.99 / 1.16 | 2.98 / 0.33 |
Not done here: the model rebuilt (Checker B), each coin's own cost, the perpetual's own prices (closes are spot's).
