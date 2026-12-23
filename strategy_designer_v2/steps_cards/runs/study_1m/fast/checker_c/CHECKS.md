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
