# F4 coin ranking (2026-12-07): the inputs of topic 69 measured on every Kraken perpetual, and the ranking they give (written before the run)

**The designer session (2026-12-07), the operator's go:** "Go, measure the inputs in a dedicated session". No model call
in the measures; public endpoints only, no key, a generic User-Agent. An analysis: no shared code changed, no ledger,
the sealed holdout never opened. Correction received from the designer session during the run: the second ranking
replaces the **250 USD** order's slippage by the **25 USD** one (the main ranking uses 250 USD).

## Purpose
One question: **in what order should the coins the venue lists be taken, once each coin's cost of trading and holding
(in Sharpe units) and its correlation with the coins already taken are counted, and where do the score and the
Kraken-units rule say to stop?**

Why: the live bot's coins must be chosen by a rule, not by hand (topic 69, next steps F4). The formula and the hard
filters were agreed on 2026-12-07; their inputs were not yet measured.

## Method (fixed before the numbers were read)
- **Universe:** every `PF_*` instrument of `/derivatives/api/v3/instruments` that is tradeable (195 on 2026-12-07).
- **Filter 2 (data somewhere, for the coin itself):** 962 + 365 = 1,327 daily closes ending the day before the run
  (2026-12-06; first needed day 2023-04-10). Looked up in order: Kraken Futures' charts API (daily, last-trade price), Kraken spot's
  public OHLC (daily; the API gives the last 720 days only), Binance's public data (`data.binance.vision`, `<COIN>USDT`
  daily klines, monthly files then daily files). Covered = first close on or before the first needed day and at most 5
  needed days missing. A coin with no covering source fails; the days of its best source are recorded.
- **Filter 3 (the venue's own history, a label):** Kraken Futures hourly candles over the last 962 days
  (`f4_coin_choice/live_history.py`'s method): first hour, number of holes (any missing hour), longest hole, warm-up
  allowed = days since the last hole (or since the first candle when there is no hole); also the warm-up counting only
  holes longer than a day.
- **Filter 4 (risk type, a flag):** our own list, sources named in `analyze.py` (the venue's category field "Privacy",
  "Stablecoin", "DEX"; `common/coins.md`: DASH; completed by name). The operator decides; nothing is removed.
- **Order book:** `/orderbook?symbol=` of every coin, 8 rounds about 25 minutes apart (about 3.5 hours), the first 60 levels
  of each side kept. Typical spread = median over the snapshots of (ask - bid) / mid. Slippage at an order of S USD =
  the cost of buying (and of selling) S USD of the coin against the book, as a share of mid, beyond half the spread; the
  average of the two sides; median over the snapshots.
- **Fee:** the taker fee of tier 0 of the coin's own fee schedule (`/feeschedules`).
- **Funding:** `/historical-funding-rates`, hourly relative rates of the last 365 days; yearly = mean x 8,760 (positive =
  longs pay); cost to use = yearly funding x v8's net long share.
- **σ_c:** standard deviation of daily simple returns over the last 365 days x √365 (a return across a missing day is not a return).
- **Correlations:** daily returns over the last 730 days; a pair needs 180 overlapping days.
- **v8's records (once):** `measure_v8.py`, the method of `f5_sizing/why_coins_move_less.py`: combined position of a
  coin-day = Σ weight × position held at the previous close, 15 books, common records, 25 coins. Net long share = Σ position / Σ |position|.
  Turnover T per coin = (yearly Σ |change of the combined position|) / (its average |position|), averaged over the coins.
- **Formula (topic 69):** cost_c = T × (½ spread + slippage + fee) ÷ σ_c + funding_c ÷ σ_c; net_c = S − cost_c, S = 1.3;
  greedy order on score = Σ net ÷ √(Σ ρ_ij). Units per normal position = account ÷ k × 0.238 ÷ (step × price), at the coin's rank k.
- **Why it cannot leak:** no strategy runs here; the inputs are costs and volatilities, never a result's sign. Funding
  and spreads are measured now and used as if stable (topic 69, assumption 3).

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| X1 | Few of the 195 pass filter 2 (most listings are recent, or stocks, forex, commodities) | counts per source | the universe that can be backtested is a few tens of coins |
| X2 | Costs are dominated by T (hundreds of full turns a year): liquid large coins keep net_c near S − 0.2 to 0.3; thin or volatile-poor coins fall far below | the net_c column | the ranking puts the large liquid coins first, as a practitioner would |
| X3 | The score rises, peaks well before the last coin, then falls | the score column | a cut exists on the score alone |
| X4 | The units rule (≥ 3) cuts earlier than the score at 250 and 500 USD, and later at 2,000 USD | first rank under 3 units per account | the account decides the cut, not the score |
| X5 | The 25 USD slippage moves the ranking little for liquid coins and much for thin ones | the two rankings side by side | order size matters only for the thin coins |

## During the run
(filled at the reading)

## Reading
(filled at the reading)
