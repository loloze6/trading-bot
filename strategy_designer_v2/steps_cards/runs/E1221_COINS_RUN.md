# Session E, 2026-12-21: E37, the coins step 7 may name, read from the data

Branch `e1221-coins-from-data`, from the working branch `ccr-6624e33e-aakrpv` at `55270952bdd` (which holds
`2f8c9a6fe52`). The operator, 2026-12-21, on line E37: "check the card and ensure reading the coin would give the same
information than data card has. Or we keep data card if it served as pre-check confirmation of data before giving it
step 7". Pushed only to this branch; never merged by this session.

## State
**Done:** the check (below: a coverage list, not a pre-check); the build (one source); its proof. Nothing running.

## The words (business terms first)
| Word | Meaning |
|---|---|
| **A coin with data** | a coin with a daily file in `trading-bot/local_data/` (`kraken_<COIN>USD_1d.csv`): 66 today |
| **A fold** | A (2022-2023), B and C (2018-2021, alternate windows), D (2024-2025): 6 windows of 4 months each (`trading-bot/backtest/research_folds.py`) |
| **A coin's windows in a fold** | the windows `common/data_use.md`'s section 3 uses, the warm-up aside: after the coin's first 90 days, no hole of more than one day, the file reaching the window's last day |
| **A pre-check** | a confirmation that the data is right (prices, holes, agreement between files) before a step uses it |
| **A coverage list** | where a coin has data (which folds, how many windows), saying nothing of its quality |

## 1. The check: the card's list is a coverage list, not a pre-check
**What the list is.** "The coins with data in each fold (the same on daily and hourly bars; listed 2026-11-18: 19 of the
66 coins)": four groups of coins and the folds they have data in, with counts for B and C. It states where data
exists; it checks nothing (no price, no hole, no comparison of files is in it). The card's one quality statement is
separate ("the daily files are the hourly bars added up by day, measured identical on 2,921 days"). Step 7 did not use
the list as a check either: `analyse.py` took every word of 2 to 5 capital letters of the whole card as the coins a line
may name (22 words, some not coins: UTC removed by hand, DVOL, VIX ...).

**Against the files today, coin by coin** (`runs/e1221_coins/card_vs_files.py`; the rule of "a coin's windows" above,
the closest of four rules tried: the file covering the window 10 of 19, with a warm-up of 395 days 13, of 475 days 11,
this rule 15):
| Coin | The card (2026-11-18) | The files today (A, B, C, D windows of 6) | Equal |
|---|---|---|---|
| BTC | A, B, C, D (all) | 6, 6, 6, 6 | yes |
| ETH | A, B, C, D (all) | 6, 6, 6, 6 | yes |
| LTC | A, B, C, D (all) | 6, 6, 6, 6 | yes |
| XMR | A, B, C, D (all) | 6, 6, 6, 6 | yes |
| XRP | A, B, C, D (all) | 5, 6, 6, 6 | yes |
| ZEC | A, B, C, D (all) | 6, 6, 6, 6 | yes |
| ADA | A, D; B and C 8 of 12 | 6, 5, 4, 6 | no: the files give 9 of 12 (B 5, C 4): one more |
| DOGE | A, D; B and C 5 of 12 | 6, 3, 2, 6 | yes |
| LINK | A, D; B and C 6 of 12 | 6, 3, 3, 6 | yes |
| TRX | A, D; B and C 4 of 12 | 6, 2, 2, 6 | yes |
| UNI | A, D; B and C 2 of 12 | 6, 1, 1, 6 | yes |
| AAVE | A, D; B and C 1 of 12 | 6, 1, 1, 6 | no: the files give 2 of 12 (2021-05, 2021-09): one more |
| AVAX | A, D only | 5, 0, 0, 6 | yes |
| SOL | A, D only | 6, 0, 0, 6 | yes |
| INJ | A, D only | 6, 0, 0, 6 | yes |
| NEAR | A (its last window only), D | 3, 0, 0, 6 | no: the files give 3 windows of A (2023-01, 2023-05, 2023-09) |
| SUI | D only | 1, 0, 0, 6 | no: the files give A's last window (2023-09) too |
| TAO | D only | 0, 0, 0, 3 | yes |
| ONDO | D only | 0, 0, 0, 4 | yes |
**15 of 19 equal, 4 not**, and in each of the 4 the card gives fewer windows than the files: ADA and AAVE one window of
B and C fewer each, NEAR two windows of A fewer, SUI A's last window. No file changed in those windows since 2026-11-18,
as far as the data tool's records tell (`trading-bot/local_data/coverage.yaml`: each of the four daily files' whole
history recorded on 2026-11-18, the day the list was written, then only extended at its end, 2026-11-18 to 2026-11-26,
recorded 2026-11-27; git's history in this checkout starts on 2026-12-03 and cannot show more). **I do not know** the rule the hand list used for these four: no single rule reproduces all 19 (the
warm-up rules that give NEAR's "last window only" break the B and C counts). The hourly files give the same windows as
the daily ones for all four (checked).

**The answer: a coverage list**, so the build below (the operator: keep the card only if it served as a pre-check).

## 2. The build: one source, derived from the files
- `common/data_coins.py`: `coins()` (the coins with a daily file), `windows(coin, folds())` (each fold's windows by the
  rule above), `render()` (the card's list), `--write` / `--check`.
- `common/data_available.md`: the hand list replaced by the rule in words and the rendered table between two markers
  (66 coins, each fold's windows of 6); "never edited by hand". The card's open point on step 7's coins is settled.
- `07_common/helper/analyse.py`: `COINS = set(data_coins.coins())`: the coins a line may name are read as data (the 66
  coins with files), not a pattern over the card's words.

## Proof
- `common/test_data_coins.py` (4 tests): the card's list is the rendering of today's files (it cannot drift without a
  failing test); the coins are the daily files and hold the hand list's 19; BTC's and SUI's windows follow the rule;
  step 7 names exactly the coins with data (MANA, which the hand list left out, is accepted; UTC and DVOL, words of the
  card, are refused).
- The 19 coins: 15 give the card's information exactly, 4 give more windows (above, each named); the 47 others are now
  listed with their folds (the card's table).
- Step 7's tests and the cards that read the data card (`07_common`, `common/test_target_box.py`,
  `reasoning/information`): 44 passed with the new tests.
