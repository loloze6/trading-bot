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
- **Order book (changed during the run, the designer session's two messages: first 12 snapshots over 1 hour, then one
  round):** `/orderbook?symbol=` of every coin, **one round** (2026-12-07 16:36 UTC, 17:36 Paris), the first 60 levels of each side kept.
  Slippage at an order of S USD = the cost of buying (and of selling) S USD of the coin against the book, as a share of mid,
  beyond half the spread; the average of the two sides. One snapshot, so "median over the snapshots" is that snapshot.
  A first plan of 8 rounds over 3.5 hours was started and stopped after round 0.
- **Typical spread (changed the same way):** the **Corwin-Schultz estimate** from Kraken Futures' hourly candles of the last
  365 days (consecutive hourly pairs, negative estimates at 0, mean over the year). The ranking uses it; the order-book
  spread is the check; where they differ by more than a factor 2 the table marks the CS value with "!".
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
- The designer session changed the plan twice (sampling 8 rounds over 3.5 h; then 12 over 1 h; then one round, spread from
  the hourly candles). Done as asked; one round exists. The sampler was stopped.
- Found: the Corwin-Schultz estimate on **hourly** bars is far from the book on liquid coins (BTC 15.9 bp against 1.3 bp
  in the book, ETH 20.6 against 0.7) and the two differ by more than 2x on **54 of the 81** ranked coins (marked "!").
  Not corrected (the brief names it for the ranking). Added, outside the brief and clearly labelled: a third ranking with the
  order-book spread, 250 USD slippage ("EXTRA"), so the designer can see what the choice does.
- Binance's monthly file for November 2026 was not yet published: the last weeks come from its daily files.

## Reading
(2026-12-07, evening Paris; files in `f4_coin_ranking/`: `inputs.csv` (all 195 coins, every column), `ranking_slip250.csv`
(main), `ranking_slip25.csv`, `ranking_book250.csv`, `analysis.json`, `v8_measures.json`, `tables.md`, the raw order books
`books.jsonl.gz` and the scripts)

**Said first: what failed, what was skipped, what is weak.**
- **One order-book snapshot per coin**, not the median of many: the spread check and the slippage rest on a single moment (Monday 17:36 Paris). A thin book at that moment counts as the coin's typical.
- **The spread used for the ranking is the Corwin-Schultz estimate and it looks wrong for liquid coins** (above). The hourly bars carry the price's own movement: the estimate is high where the coin is calm and the book tight.
- **Slippage is 0 for 57 of the 81 ranked coins at 250 USD** (the best level holds that much): the largest is 12.9 bp (250 USD) and 6.8 bp (25 USD). It therefore changes almost nothing (below).
- **Turnover T = 187 a year is measured on daily snapshots of unrounded positions** (25 coins, 15 books): moves inside a day are not seen, and the live bot rounds to Kraken's units, which removes small moves. T is probably high for live; it multiplies every trade cost.
- **Funding is a backward look at one year** and moves some coins a lot (AXS, DEXE, CTSI, MOVR rank first largely because shorts paid them: their funding part is negative, they gain from the portfolio's net long side). 14 coins have a net above S = 1.3 for that reason. Topic 69 calls funding a daily criterion; it is used here as the brief says.
- Kraken spot never covers filter 2 (720 days at most). Corwin-Schultz and funding-year are not checked against a second source.
- Not done: no second source for the order book; no correlation gaps (0 pairs under 180 overlapping days).

**Counts per filter (195 listed; 195 tradeable):**
| Filter | Count |
|---|---|
| 1 listed and tradeable | 195 |
| 2 data covering 1,327 days | **81 pass** (Kraken Futures 60, Binance 21, Kraken spot 0); **114 fail** (15 xStocks, 13 equities, 6 commodities, 3 pre-IPO shares, 2 forex and most coins listed after April 2023) |
| 2, the v8 coins (25 + 7) | 28 of 32 pass; fail: ONDO 970 days, TAO 970, SUI 1,314, PEPE 1,312 (SUI and PEPE miss by 13 to 15 days) |
| 3 venue history 962 days, among the 81 | 63 have all 962 days with no hole; 18 allow less (listed later, or a hole); 2 have a hole: FET (3,353 h, warm-up 739 d), DEXE (50 h, warm-up 460 d) |
| 4 risk flag, among the 81 | 9 flagged: privacy 4 (XMR, ZEC, DASH, ZEN), stablecoin or tokenised gold 3 (USDT, USDC, PAXG), exchange token 1 (BNB), algorithmic-stablecoin ecosystem 1 (LUNA2); 13 of the 195 |
The risk list is ours (`analyze.py`), the operator decides. Ranked: 81 (no coin passing 1 and 2 lacked an input).

**Inputs measured once:** taker fee 5 bp (tier 0, the same on every schedule used); v8 net long share 0.627 (81 % of the position is long, 19 % short); T = 187 (158 to 208 by coin); S = 1.3. Median over the 81: yearly σ 0.86, spread 19 bp (CS) against 17 bp (book).

**Outcome:**
| # | Result |
|---|---|
| X1 | confirmed: 81 of 195 |
| X2 | **not as expected for the large coins**: BTC, ETH, SOL, XRP, DOGE rank 75, 76, 74, 69, 77 of 81 under the main ranking (47, 53, 46, 38, 63 with the book spread). Reason: with the same S, a calmer coin has a higher cost in Sharpe units (the same cost divided by a smaller σ), and large coins are the most correlated with the rest. Net is low for stable coins (USDC −2.73, EUR −2.18, USDT −1.41: σ of 1 to 7 %) |
| X3 | confirmed: the score **peaks at rank 8** (2.31) and falls to 1.32 at rank 81; it is flat on the way down (2.22 at rank 15, 2.00 at rank 30) |
| X4 | **units fall below 3 for the first time at rank 7 (250 USD), 16 (500), 16 (1,000) and 62 (2,000)**; at the score's peak (8 coins) only one coin is under 3 units at 250 USD, none at the other accounts. So at 500 USD and above the score's peak comes first |
| X5 | confirmed, more strongly: the 25 USD ranking has the same top 30 coins, rank correlation 0.998, same peak rank 8 |

**Step back: what does it show, and what one change would a practitioner make?**
- The ranking as asked puts thin, volatile alts first and the large coins last. Much of that comes from two inputs that are weak today: the Corwin-Schultz spread (contradicted by the book on 54 of 81 coins) and one year of funding. The cut at 8 coins rests on a score that is nearly flat (rank 4 to 15 within 4 %), so it is not a firm number.
- One change: **replace the Corwin-Schultz estimate** (a daily-bar method used on hourly bars) with the median of order-book snapshots, taken at least 12 times over a day or two, and rerun; the extra table shows the effect (top 30 shares 23 coins with the main one, rank correlation 0.69). Then decide whether funding belongs in the ranking (topic 69 says it is a daily criterion).
- Untested aspects: the real turnover with rounding to units; the spread at other hours of the day; a second year of funding.

## The tables
Columns: `net` = 1.3 − cost; `trade cost` and `funding` are the two parts of cost in Sharpe units per year (funding negative = a gain); `u250` to `u2000` = units per normal position at that account at the coin's rank (a star: under 3); `warm-up d` = days the venue's hourly history allows; `v8` = the coin was in v8's 25 or its 7 final coins; "!" = spread estimate and book differ by more than 2x.

### MAIN: Corwin-Schultz spread, 250 USD order's slippage (81 coins; score peaks at rank 8)

| rank | coin | category | spread CS bp | spread book bp | net | trade cost | funding | cost | score | u250 | u500 | u1000 | u2000 | source | warm-up d | risk | v8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CTSI | venue: DeFi | 9.6 ! | 48.6 | 1.63 | 0.16 | -0.49 | -0.33 | 1.63 | 3599.0 | 7198.0 | 14396.0 | 28792.0 | Binance | 922 |  |  |
| 2 | DEXE | venue: AI | 28.5 | 42.6 | 1.60 | 0.17 | -0.47 | -0.30 | 2.13 | 316.1 | 632.1 | 1264.3 | 2528.5 | Binance | 460 |  |  |
| 3 | SUPER | venue: DeFi | 6.4 ! | 46.8 | 1.61 | 0.19 | -0.49 | -0.31 | 2.28 | 197.2 | 394.4 | 788.8 | 1577.6 | Binance | 956 |  |  |
| 4 | LPT | venue: Community | 13.6 | 25.4 | 1.44 | 0.29 | -0.43 | -0.14 | 2.29 | 163.8 | 327.7 | 655.3 | 1310.6 | Kraken Futures | 962 |  |  |
| 5 | ALICE | venue: Gaming | 9.5 ! | 41.1 | 1.44 | 0.14 | -0.28 | -0.14 | 2.30 | 148.0 | 296.1 | 592.1 | 1184.3 | Kraken Futures | 962 |  |  |
| 6 | MOVR | venue: Web3 | 18.0 | 23.9 | 1.31 | 0.14 | -0.15 | -0.01 | 2.30 | 148.2 | 296.5 | 592.9 | 1185.8 | Binance | 936 |  |  |
| 7 | PAXG | venue: Stablecoin | 6.4 ! | 1.3 | 0.58 | 0.52 | +0.20 | 0.72 | 2.30 | 2.3* | 4.6 | 9.1 | 18.2 | Binance | 962 | stablecoin / tokenised gold (venue category) |  |
| 8 **peak** | SYN | venue: Layer 2 | 36.8 | 30.6 | 1.07 | 0.21 | +0.02 | 0.23 | 2.31 | 113.6 | 227.2 | 454.5 | 909.0 | Binance | 837 |  |  |
| 9 | YFI | venue: DeFi | 5.5 ! | 63.7 | 1.50 | 0.18 | -0.38 | -0.20 | 2.31 | 46.7 | 93.5 | 187.0 | 374.0 | Kraken Futures | 962 |  |  |
| 10 | FLOW | venue: Layer 1 | 13.4 ! | 81.6 | 1.47 | 0.20 | -0.37 | -0.17 | 2.30 | 484.3 | 968.5 | 1937.0 | 3874.0 | Kraken Futures | 962 |  |  |
| 11 | BICO | venue: Web3 | 19.6 ! | 52.4 | 1.29 | 0.16 | -0.15 | 0.01 | 2.29 | 709.5 | 1419.0 | 2838.0 | 5676.1 | Binance | 950 |  |  |
| 12 | CFX | venue: Web3 | 7.8 ! | 33.2 | 1.32 | 0.20 | -0.22 | -0.02 | 2.27 | 182.6 | 365.2 | 730.4 | 1460.8 | Binance | 962 |  |  |
| 13 | QNT | venue: DeFi | 18.3 ! | 5.2 | 1.04 | 0.21 | +0.05 | 0.26 | 2.25 | 3.9 | 7.9 | 15.7 | 31.5 | Kraken Futures | 962 |  |  |
| 14 | TRB | venue: DeFi | 5.9 ! | 17.7 | 1.47 | 0.17 | -0.34 | -0.17 | 2.23 | 37.5 | 75.0 | 150.0 | 300.0 | Binance | 899 |  |  |
| 15 | TRX | Smart-contract platforms | 5.6 | 6.8 | 1.00 | 0.54 | -0.24 | 0.30 | 2.22 | 15.0 | 29.9 | 59.8 | 119.7 | Kraken Futures | 962 |  | portfolio25 |
| 16 | ZEC | Privacy | 45.5 ! | 10.9 | 0.92 | 0.39 | -0.01 | 0.38 | 2.20 | 0.5* | 1.0* | 2.0* | 4.0 | Kraken Futures | 962 | privacy | portfolio25 |
| 17 | AXS | venue: Gaming | 24.0 | 15.5 | 1.47 | 0.28 | -0.45 | -0.17 | 2.19 | 67.5 | 135.0 | 270.0 | 540.0 | Kraken Futures | 962 |  |  |
| 18 | C98 | venue: DeFi | 6.5 ! | 42.9 | 1.32 | 0.20 | -0.22 | -0.02 | 2.17 | 472.8 | 945.6 | 1891.3 | 3782.6 | Binance | 928 |  |  |
| 19 | TLM | venue: Gaming | 16.2 ! | 40.8 | 1.28 | 0.17 | -0.15 | 0.02 | 2.16 | 425.8 | 851.5 | 1703.1 | 3406.1 | Binance | 915 |  |  |
| 20 | LUNA2 | venue: Layer 1 | 4.1 ! | 64.4 | 1.22 | 0.14 | -0.07 | 0.08 | 2.14 | 1125.4 | 2250.8 | 4501.5 | 9003.1 | Kraken Futures | 962 | algorithmic stablecoin ecosystem |  |
| 21 | QTUM | venue: DeFi | 5.0 ! | 17.6 | 1.38 | 0.21 | -0.29 | -0.08 | 2.13 | 5.0 | 10.0 | 20.0 | 39.9 | Kraken Futures | 962 |  |  |
| 22 | DASH | Privacy | 33.5 ! | 6.7 | 1.00 | 0.33 | -0.03 | 0.30 | 2.11 | 0.9* | 1.8* | 3.6 | 7.3 | Kraken Futures | 962 | privacy | final7 |
| 23 | CAKE | venue: DeFi | 4.0 ! | 24.3 | 1.33 | 0.20 | -0.23 | -0.03 | 2.10 | 2.0* | 3.9 | 7.8 | 15.7 | Binance | 748 |  |  |
| 24 | RAY | venue: DeFi | 17.2 | 9.3 | 1.26 | 0.25 | -0.21 | 0.04 | 2.09 | 2.1* | 4.2 | 8.3 | 16.7 | Binance | 774 |  |  |
| 25 | BAT | Applications | 12.5 ! | 29.1 | 1.23 | 0.20 | -0.14 | 0.07 | 2.07 | 38.5 | 76.9 | 153.9 | 307.8 | Kraken Futures | 962 |  |  |
| 26 | ZEN | venue: DeFi | 17.2 | 33.0 | 1.07 | 0.27 | -0.04 | 0.23 | 2.05 | 6.9 | 13.7 | 27.4 | 54.9 | Binance | 732 | privacy |  |
| 27 | COMP | venue: DeFi | 12.1 | 17.4 | 1.26 | 0.27 | -0.23 | 0.04 | 2.04 | 1.9* | 3.8 | 7.7 | 15.4 | Kraken Futures | 962 |  |  |
| 28 | ROSE | venue: AI | 6.9 ! | 23.3 | 1.29 | 0.15 | -0.14 | 0.01 | 2.03 | 619.5 | 1239.0 | 2478.0 | 4956.0 | Binance | 772 |  |  |
| 29 | XMR | Privacy | 31.8 | 26.4 | 0.72 | 0.45 | +0.13 | 0.58 | 2.01 | 0.7* | 1.3* | 2.6* | 5.3 | Kraken Futures | 962 | privacy | portfolio25 |
| 30 | SNX | venue: DeFi | 16.4 ! | 43.8 | 1.16 | 0.29 | -0.15 | 0.14 | 2.00 | 17.4 | 34.7 | 69.4 | 138.9 | Kraken Futures | 962 |  |  |
| 31 | SAND | venue: Gaming | 19.1 | 21.2 | 1.27 | 0.27 | -0.24 | 0.03 | 1.98 | 67.7 | 135.3 | 270.7 | 541.4 | Kraken Futures | 962 |  |  |
| 32 | RUNE | venue: DeFi | 15.2 ! | 49.6 | 1.03 | 0.30 | -0.03 | 0.27 | 1.96 | 4.2 | 8.4 | 16.7 | 33.5 | Kraken Futures | 962 |  |  |
| 33 | XTZ | venue: Layer 1 | 16.9 ! | 35.5 | 1.12 | 0.33 | -0.15 | 0.18 | 1.94 | 9.1 | 18.3 | 36.5 | 73.1 | Kraken Futures | 962 |  |  |
| 34 | ICP | venue: Layer 1 | 27.5 ! | 12.4 | 1.01 | 0.38 | -0.09 | 0.29 | 1.92 | 10.8 | 21.6 | 43.3 | 86.5 | Kraken Futures | 962 |  |  |
| 35 | XLM | Payments / store of value | 24.6 ! | 10.6 | 0.91 | 0.41 | -0.02 | 0.39 | 1.91 | 13.8 | 27.7 | 55.3 | 110.7 | Kraken Futures | 962 |  | final7 |
| 36 | BCH | Payments / store of value | 21.0 ! | 3.8 | 0.88 | 0.43 | -0.01 | 0.42 | 1.89 | 0.9* | 1.8* | 3.6 | 7.1 | Kraken Futures | 962 |  | portfolio25 |
| 37 | IOTX | venue: DePIN | 4.4 ! | 26.1 | 0.98 | 0.17 | +0.16 | 0.32 | 1.87 | 83.9 | 167.8 | 335.7 | 671.4 | Binance | 717 |  |  |
| 38 | CHZ | venue: Community | 21.6 | 29.7 | 1.12 | 0.33 | -0.15 | 0.18 | 1.86 | 221.1 | 442.1 | 884.3 | 1768.6 | Kraken Futures | 962 |  |  |
| 39 | STX | venue: DeFi | 18.3 | 26.9 | 1.12 | 0.29 | -0.11 | 0.18 | 1.84 | 7.2 | 14.3 | 28.7 | 57.4 | Kraken Futures | 962 |  |  |
| 40 | ALGO | Smart-contract platforms | 23.6 | 12.5 | 1.00 | 0.39 | -0.08 | 0.30 | 1.83 | 13.2 | 26.5 | 53.0 | 106.0 | Kraken Futures | 962 |  | portfolio25 |
| 41 | EGLD | venue: Layer 1 | 13.4 ! | 32.7 | 1.11 | 0.26 | -0.08 | 0.19 | 1.81 | 79.0 | 158.0 | 316.1 | 632.1 | Kraken Futures | 962 |  |  |
| 42 | JASMY | venue: Web3 | 22.9 | 21.7 | 1.05 | 0.35 | -0.10 | 0.25 | 1.80 | 511.0 | 1022.0 | 2044.1 | 4088.1 | Kraken Futures | 962 |  |  |
| 43 | APE | venue: Community | 25.6 ! | 81.4 | 0.91 | 0.49 | -0.10 | 0.39 | 1.78 | 37.6 | 75.2 | 150.4 | 300.7 | Kraken Futures | 962 |  |  |
| 44 | HBAR | venue: Layer 1 | 19.5 | 10.1 | 0.92 | 0.39 | -0.01 | 0.38 | 1.77 | 27.1 | 54.3 | 108.5 | 217.1 | Binance | 895 |  |  |
| 45 | FIL | Data / infrastructure | 28.2 ! | 7.4 | 0.95 | 0.41 | -0.06 | 0.35 | 1.76 | 32.3 | 64.7 | 129.3 | 258.6 | Kraken Futures | 962 |  | portfolio25 |
| 46 | ATOM | Smart-contract platforms | 21.8 | 28.7 | 1.05 | 0.43 | -0.18 | 0.25 | 1.74 | 12.3 | 24.7 | 49.4 | 98.8 | Kraken Futures | 962 |  | portfolio25 |
| 47 | SUSHI | venue: DeFi | 19.0 ! | 40.6 | 1.07 | 0.31 | -0.08 | 0.23 | 1.73 | 10.3 | 20.5 | 41.0 | 82.1 | Kraken Futures | 962 |  |  |
| 48 | GRT | Data / infrastructure | 15.3 | 20.2 | 1.13 | 0.35 | -0.19 | 0.17 | 1.72 | 83.6 | 167.3 | 334.5 | 669.1 | Kraken Futures | 962 |  | portfolio25 |
| 49 | IMX | venue: Layer 2 | 13.7 ! | 35.1 | 1.06 | 0.26 | -0.02 | 0.24 | 1.70 | 16.4 | 32.7 | 65.4 | 130.9 | Kraken Futures | 962 |  |  |
| 50 | AAVE | Decentralised finance | 27.4 ! | 5.9 | 0.91 | 0.41 | -0.02 | 0.39 | 1.69 | 1.4* | 2.8* | 5.6 | 11.3 | Kraken Futures | 962 |  | portfolio25 |
| 51 | MANA | Applications | 16.4 | 15.8 | 1.11 | 0.35 | -0.16 | 0.19 | 1.68 | 23.0 | 45.9 | 91.9 | 183.7 | Kraken Futures | 962 |  |  |
| 52 | CVX | venue: DeFi | 10.9 ! | 51.5 | 0.81 | 0.19 | +0.30 | 0.49 | 1.67 | 1.4* | 2.7* | 5.5 | 11.0 | Kraken Futures | 962 |  |  |
| 53 | LDO | Decentralised finance | 23.0 | 15.1 | 0.97 | 0.35 | -0.02 | 0.33 | 1.66 | 5.7 | 11.3 | 22.6 | 45.3 | Kraken Futures | 962 |  | portfolio25 |
| 54 | UNI | Decentralised finance | 31.5 ! | 5.1 | 0.89 | 0.42 | -0.01 | 0.41 | 1.65 | 2.8* | 5.6 | 11.2 | 22.5 | Kraken Futures | 962 |  | final7 |
| 55 | APT | venue: Layer 1 | 25.2 ! | 8.6 | 1.00 | 0.37 | -0.07 | 0.30 | 1.64 | 30.8 | 61.6 | 123.2 | 246.3 | Kraken Futures | 962 |  |  |
| 56 | ARB | venue: Layer 2 | 29.6 ! | 10.6 | 0.95 | 0.37 | -0.02 | 0.35 | 1.63 | 10.2 | 20.5 | 40.9 | 81.9 | Kraken Futures | 962 |  |  |
| 57 | OP | venue: Layer 2 | 25.8 ! | 9.4 | 0.99 | 0.35 | -0.05 | 0.31 | 1.62 | 16.3 | 32.7 | 65.4 | 130.8 | Kraken Futures | 962 |  |  |
| 58 | ENS | venue: DeFi | 13.2 | 24.7 | 1.05 | 0.27 | -0.02 | 0.25 | 1.61 | 3.6 | 7.2 | 14.4 | 28.9 | Kraken Futures | 962 |  |  |
| 59 | ETC | venue: Layer 1 | 15.2 | 10.6 | 1.05 | 0.36 | -0.11 | 0.25 | 1.60 | 2.1* | 4.3 | 8.6 | 17.1 | Kraken Futures | 962 |  |  |
| 60 | FET | AI | 32.9 | 17.3 | 0.89 | 0.41 | +0.01 | 0.41 | 1.59 | 10.7 | 21.4 | 42.9 | 85.8 | Kraken Futures | 739 |  | final7 |
| 61 | DYDX | venue: DeFi | 27.6 | 22.8 | 0.90 | 0.36 | +0.05 | 0.40 | 1.58 | 18.5 | 37.1 | 74.2 | 148.3 | Kraken Futures | 962 |  |  |
| 62 | NEAR | Smart-contract platforms | 39.0 ! | 4.7 | 0.87 | 0.44 | -0.01 | 0.43 | 1.57 | 0.3* | 0.7* | 1.4* | 2.8* | Kraken Futures | 962 |  | portfolio25 |
| 63 | ADA | Smart-contract platforms | 27.2 ! | 5.4 | 0.86 | 0.46 | -0.02 | 0.44 | 1.56 | 7.3 | 14.6 | 29.3 | 58.6 | Kraken Futures | 962 |  | portfolio25 |
| 64 | CRV | Decentralised finance | 30.0 | 15.6 | 0.87 | 0.44 | -0.01 | 0.43 | 1.55 | 7.2 | 14.5 | 29.0 | 58.0 | Kraken Futures | 962 |  | portfolio25 |
| 65 | BNB | venue: Layer 1 | 13.1 ! | 5.8 | 0.82 | 0.45 | +0.03 | 0.48 | 1.54 | 0.2* | 0.4* | 0.8* | 1.6* | Binance | 962 | exchange token |  |
| 66 | RSR | venue: DeFi | 8.6 ! | 19.2 | 0.84 | 0.21 | +0.25 | 0.46 | 1.54 | 912.1 | 1824.3 | 3648.6 | 7297.1 | Binance | 803 |  |  |
| 67 | INJ | Decentralised finance | 33.7 ! | 7.6 | 0.90 | 0.42 | -0.02 | 0.40 | 1.53 | 1.7* | 3.4 | 6.8 | 13.5 | Kraken Futures | 962 |  | portfolio25 |
| 68 | DOT | Smart-contract platforms | 27.1 ! | 5.8 | 0.94 | 0.42 | -0.06 | 0.36 | 1.52 | 16.9 | 33.8 | 67.6 | 135.3 | Kraken Futures | 962 |  | portfolio25 |
| 69 | XRP | Payments / store of value | 22.3 ! | 1.3 | 0.80 | 0.49 | +0.01 | 0.50 | 1.51 | 1.1* | 2.2* | 4.4 | 8.7 | Kraken Futures | 962 |  | portfolio25 |
| 70 | SHIB | Meme | 19.1 | 12.2 | 0.96 | 0.40 | -0.06 | 0.34 | 1.50 | 259.2 | 518.4 | 1036.9 | 2073.7 | Binance | 962 |  | final7 |
| 71 | GALA | venue: Gaming | 25.2 | 16.4 | 0.98 | 0.39 | -0.07 | 0.32 | 1.50 | 687.1 | 1374.2 | 2748.4 | 5496.8 | Kraken Futures | 962 |  |  |
| 72 | LTC | Payments / store of value | 20.0 ! | 8.6 | 0.81 | 0.50 | -0.01 | 0.49 | 1.49 | 2.4* | 4.7 | 9.5 | 19.0 | Kraken Futures | 962 |  | portfolio25 |
| 73 | AVAX | Smart-contract platforms | 23.6 ! | 5.3 | 0.89 | 0.43 | -0.03 | 0.41 | 1.48 | 14.5 | 29.0 | 57.9 | 115.8 | Kraken Futures | 962 |  | portfolio25 |
| 74 | SOL | Smart-contract platforms | 23.8 ! | 3.3 | 0.80 | 0.50 | +0.00 | 0.50 | 1.47 | 1.3* | 2.7* | 5.3 | 10.7 | Kraken Futures | 962 |  | final7 |
| 75 | BTC | Payments / store of value | 15.9 ! | 1.3 | 0.74 | 0.51 | +0.05 | 0.56 | 1.46 | 0.2* | 0.3* | 0.7* | 1.3* | Kraken Futures | 962 |  | portfolio25 |
| 76 | ETH | Smart-contract platforms | 20.6 ! | 0.7 | 0.80 | 0.46 | +0.04 | 0.50 | 1.46 | 0.5* | 1.1* | 2.2* | 4.3 | Kraken Futures | 962 |  | portfolio25 |
| 77 | DOGE | Meme | 23.3 ! | 4.1 | 0.82 | 0.46 | +0.02 | 0.48 | 1.45 | 15.8 | 31.6 | 63.1 | 126.3 | Kraken Futures | 962 |  | portfolio25 |
| 78 | LINK | Data / infrastructure | 22.8 ! | 2.7 | 0.78 | 0.51 | +0.01 | 0.52 | 1.44 | 1.0* | 2.0* | 4.1 | 8.2 | Kraken Futures | 962 |  | final7 |
| 79 | USDT | venue: Stablecoin | 0.2 ! | 1.0 | -1.41 | 6.36 | -3.66 | 2.71 | 1.41 | 0.8* | 1.5* | 3.0 | 6.0 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |
| 80 | EUR | venue: Forex | 0.2 ! | 25.3 | -2.18 | 1.36 | +2.11 | 3.48 | 1.37 | 0.7* | 1.4* | 2.7* | 5.5 | Binance | 598 |  |  |
| 81 | USDC | venue: Stablecoin | 0.1 ! | 7.0 | -2.73 | 7.23 | -3.20 | 4.03 | 1.32 | 0.7* | 1.5* | 2.9* | 5.9 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |

### Corwin-Schultz spread, 25 USD order's slippage (81 coins; score peaks at rank 8)

| rank | coin | category | spread CS bp | spread book bp | net | trade cost | funding | cost | score | u250 | u500 | u1000 | u2000 | source | warm-up d | risk | v8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CTSI | venue: DeFi | 9.6 ! | 48.6 | 1.63 | 0.16 | -0.49 | -0.33 | 1.63 | 3599.0 | 7198.0 | 14396.0 | 28792.0 | Binance | 922 |  |  |
| 2 | DEXE | venue: AI | 28.5 | 42.6 | 1.60 | 0.17 | -0.47 | -0.30 | 2.13 | 316.1 | 632.1 | 1264.3 | 2528.5 | Binance | 460 |  |  |
| 3 | SUPER | venue: DeFi | 6.4 ! | 46.8 | 1.61 | 0.19 | -0.49 | -0.31 | 2.28 | 197.2 | 394.4 | 788.8 | 1577.6 | Binance | 956 |  |  |
| 4 | LPT | venue: Community | 13.6 | 25.4 | 1.44 | 0.29 | -0.43 | -0.14 | 2.30 | 163.8 | 327.7 | 655.3 | 1310.6 | Kraken Futures | 962 |  |  |
| 5 | ALICE | venue: Gaming | 9.5 ! | 41.1 | 1.44 | 0.14 | -0.28 | -0.14 | 2.30 | 148.0 | 296.1 | 592.1 | 1184.3 | Kraken Futures | 962 |  |  |
| 6 | MOVR | venue: Web3 | 18.0 | 23.9 | 1.31 | 0.14 | -0.15 | -0.01 | 2.30 | 148.2 | 296.5 | 592.9 | 1185.8 | Binance | 936 |  |  |
| 7 | PAXG | venue: Stablecoin | 6.4 ! | 1.3 | 0.58 | 0.52 | +0.20 | 0.72 | 2.31 | 2.3* | 4.6 | 9.1 | 18.2 | Binance | 962 | stablecoin / tokenised gold (venue category) |  |
| 8 **peak** | SYN | venue: Layer 2 | 36.8 | 30.6 | 1.07 | 0.21 | +0.02 | 0.23 | 2.31 | 113.6 | 227.2 | 454.5 | 909.0 | Binance | 837 |  |  |
| 9 | YFI | venue: DeFi | 5.5 ! | 63.7 | 1.50 | 0.18 | -0.38 | -0.20 | 2.31 | 46.7 | 93.5 | 187.0 | 374.0 | Kraken Futures | 962 |  |  |
| 10 | FLOW | venue: Layer 1 | 13.4 ! | 81.6 | 1.47 | 0.20 | -0.37 | -0.17 | 2.30 | 484.3 | 968.5 | 1937.0 | 3874.0 | Kraken Futures | 962 |  |  |
| 11 | BICO | venue: Web3 | 19.6 ! | 52.4 | 1.29 | 0.16 | -0.15 | 0.01 | 2.29 | 709.5 | 1419.0 | 2838.0 | 5676.1 | Binance | 950 |  |  |
| 12 | CFX | venue: Web3 | 7.8 ! | 33.2 | 1.32 | 0.20 | -0.22 | -0.02 | 2.27 | 182.6 | 365.2 | 730.4 | 1460.8 | Binance | 962 |  |  |
| 13 | QNT | venue: DeFi | 18.3 ! | 5.2 | 1.05 | 0.20 | +0.05 | 0.25 | 2.25 | 3.9 | 7.9 | 15.7 | 31.5 | Kraken Futures | 962 |  |  |
| 14 | TRB | venue: DeFi | 5.9 ! | 17.7 | 1.47 | 0.17 | -0.34 | -0.17 | 2.24 | 37.5 | 75.0 | 150.0 | 300.0 | Binance | 899 |  |  |
| 15 | TRX | Smart-contract platforms | 5.6 | 6.8 | 1.00 | 0.54 | -0.24 | 0.30 | 2.22 | 15.0 | 29.9 | 59.8 | 119.7 | Kraken Futures | 962 |  | portfolio25 |
| 16 | C98 | venue: DeFi | 6.5 ! | 42.9 | 1.37 | 0.15 | -0.22 | -0.07 | 2.20 | 531.9 | 1063.8 | 2127.7 | 4255.4 | Binance | 928 |  |  |
| 17 | ZEC | Privacy | 45.5 ! | 10.9 | 0.92 | 0.39 | -0.01 | 0.38 | 2.19 | 0.5* | 0.9* | 1.9* | 3.7 | Kraken Futures | 962 | privacy | portfolio25 |
| 18 | AXS | venue: Gaming | 24.0 | 15.5 | 1.47 | 0.28 | -0.45 | -0.17 | 2.18 | 63.8 | 127.5 | 255.0 | 510.0 | Kraken Futures | 962 |  |  |
| 19 | TLM | venue: Gaming | 16.2 ! | 40.8 | 1.28 | 0.17 | -0.15 | 0.02 | 2.16 | 425.8 | 851.5 | 1703.1 | 3406.1 | Binance | 915 |  |  |
| 20 | QTUM | venue: DeFi | 5.0 ! | 17.6 | 1.38 | 0.21 | -0.29 | -0.08 | 2.15 | 5.2 | 10.5 | 21.0 | 41.9 | Kraken Futures | 962 |  |  |
| 21 | LUNA2 | venue: Layer 1 | 4.1 ! | 64.4 | 1.22 | 0.14 | -0.07 | 0.08 | 2.13 | 1071.8 | 2143.6 | 4287.2 | 8574.4 | Kraken Futures | 962 | algorithmic stablecoin ecosystem |  |
| 22 | DASH | Privacy | 33.5 ! | 6.7 | 1.00 | 0.33 | -0.03 | 0.30 | 2.12 | 0.9* | 1.8* | 3.6 | 7.3 | Kraken Futures | 962 | privacy | final7 |
| 23 | CAKE | venue: DeFi | 4.0 ! | 24.3 | 1.33 | 0.20 | -0.23 | -0.03 | 2.11 | 2.0* | 3.9 | 7.8 | 15.7 | Binance | 748 |  |  |
| 24 | RAY | venue: DeFi | 17.2 | 9.3 | 1.26 | 0.25 | -0.21 | 0.04 | 2.09 | 2.1* | 4.2 | 8.3 | 16.7 | Binance | 774 |  |  |
| 25 | BAT | Applications | 12.5 ! | 29.1 | 1.23 | 0.20 | -0.14 | 0.07 | 2.07 | 38.5 | 76.9 | 153.9 | 307.8 | Kraken Futures | 962 |  |  |
| 26 | ZEN | venue: DeFi | 17.2 | 33.0 | 1.07 | 0.27 | -0.04 | 0.23 | 2.06 | 6.9 | 13.7 | 27.4 | 54.9 | Binance | 732 | privacy |  |
| 27 | COMP | venue: DeFi | 12.1 | 17.4 | 1.27 | 0.26 | -0.23 | 0.03 | 2.04 | 1.9* | 3.8 | 7.7 | 15.4 | Kraken Futures | 962 |  |  |
| 28 | ROSE | venue: AI | 6.9 ! | 23.3 | 1.29 | 0.15 | -0.14 | 0.01 | 2.03 | 619.5 | 1239.0 | 2478.0 | 4956.0 | Binance | 772 |  |  |
| 29 | XMR | Privacy | 31.8 | 26.4 | 0.72 | 0.45 | +0.13 | 0.58 | 2.02 | 0.7* | 1.3* | 2.6* | 5.3 | Kraken Futures | 962 | privacy | portfolio25 |
| 30 | SNX | venue: DeFi | 16.4 ! | 43.8 | 1.16 | 0.29 | -0.15 | 0.14 | 2.00 | 17.4 | 34.7 | 69.4 | 138.9 | Kraken Futures | 962 |  |  |
| 31 | SAND | venue: Gaming | 19.1 | 21.2 | 1.27 | 0.27 | -0.24 | 0.03 | 1.98 | 67.7 | 135.3 | 270.7 | 541.4 | Kraken Futures | 962 |  |  |
| 32 | RUNE | venue: DeFi | 15.2 ! | 49.6 | 1.03 | 0.30 | -0.03 | 0.27 | 1.96 | 4.2 | 8.4 | 16.7 | 33.5 | Kraken Futures | 962 |  |  |
| 33 | XTZ | venue: Layer 1 | 16.9 ! | 35.5 | 1.12 | 0.33 | -0.15 | 0.18 | 1.95 | 9.1 | 18.3 | 36.5 | 73.1 | Kraken Futures | 962 |  |  |
| 34 | APE | venue: Community | 25.6 ! | 81.4 | 1.01 | 0.39 | -0.10 | 0.29 | 1.93 | 47.5 | 95.1 | 190.2 | 380.3 | Kraken Futures | 962 |  |  |
| 35 | BCH | Payments / store of value | 21.0 ! | 3.8 | 0.91 | 0.41 | -0.01 | 0.39 | 1.91 | 0.9* | 1.8* | 3.7 | 7.3 | Kraken Futures | 962 |  | portfolio25 |
| 36 | ICP | venue: Layer 1 | 27.5 ! | 12.4 | 1.01 | 0.38 | -0.09 | 0.29 | 1.89 | 10.2 | 20.4 | 40.9 | 81.7 | Kraken Futures | 962 |  |  |
| 37 | XLM | Payments / store of value | 24.6 ! | 10.6 | 0.91 | 0.41 | -0.02 | 0.39 | 1.88 | 13.1 | 26.2 | 52.3 | 104.7 | Kraken Futures | 962 |  | final7 |
| 38 | IOTX | venue: DePIN | 4.4 ! | 26.1 | 0.98 | 0.17 | +0.16 | 0.32 | 1.86 | 81.7 | 163.4 | 326.9 | 653.7 | Binance | 717 |  |  |
| 39 | STX | venue: DeFi | 18.3 | 26.9 | 1.12 | 0.29 | -0.11 | 0.18 | 1.85 | 7.2 | 14.3 | 28.7 | 57.4 | Kraken Futures | 962 |  |  |
| 40 | CHZ | venue: Community | 21.6 | 29.7 | 1.12 | 0.33 | -0.15 | 0.18 | 1.83 | 210.0 | 420.0 | 840.1 | 1680.1 | Kraken Futures | 962 |  |  |
| 41 | ALGO | Smart-contract platforms | 23.6 | 12.5 | 1.00 | 0.39 | -0.08 | 0.30 | 1.82 | 12.9 | 25.9 | 51.7 | 103.4 | Kraken Futures | 962 |  | portfolio25 |
| 42 | EGLD | venue: Layer 1 | 13.4 ! | 32.7 | 1.11 | 0.26 | -0.08 | 0.19 | 1.80 | 77.1 | 154.3 | 308.5 | 617.1 | Kraken Futures | 962 |  |  |
| 43 | JASMY | venue: Web3 | 22.9 | 21.7 | 1.05 | 0.35 | -0.10 | 0.25 | 1.79 | 499.1 | 998.3 | 1996.5 | 3993.0 | Kraken Futures | 962 |  |  |
| 44 | GRT | Data / infrastructure | 15.3 | 20.2 | 1.19 | 0.30 | -0.19 | 0.11 | 1.78 | 91.2 | 182.5 | 365.0 | 729.9 | Kraken Futures | 962 |  | portfolio25 |
| 45 | HBAR | venue: Layer 1 | 19.5 | 10.1 | 0.93 | 0.39 | -0.01 | 0.37 | 1.76 | 26.5 | 53.1 | 106.1 | 212.2 | Binance | 895 |  |  |
| 46 | FIL | Data / infrastructure | 28.2 ! | 7.4 | 0.96 | 0.39 | -0.06 | 0.34 | 1.75 | 31.6 | 63.3 | 126.5 | 253.0 | Kraken Futures | 962 |  | portfolio25 |
| 47 | ATOM | Smart-contract platforms | 21.8 | 28.7 | 1.05 | 0.43 | -0.18 | 0.25 | 1.74 | 12.1 | 24.2 | 48.3 | 96.7 | Kraken Futures | 962 |  | portfolio25 |
| 48 | SUSHI | venue: DeFi | 19.0 ! | 40.6 | 1.07 | 0.31 | -0.08 | 0.23 | 1.72 | 10.0 | 20.1 | 40.2 | 80.4 | Kraken Futures | 962 |  |  |
| 49 | IMX | venue: Layer 2 | 13.7 ! | 35.1 | 1.06 | 0.26 | -0.02 | 0.24 | 1.71 | 16.4 | 32.7 | 65.4 | 130.9 | Kraken Futures | 962 |  |  |
| 50 | AAVE | Decentralised finance | 27.4 ! | 5.9 | 0.91 | 0.41 | -0.02 | 0.39 | 1.70 | 1.4* | 2.8* | 5.6 | 11.3 | Kraken Futures | 962 |  | portfolio25 |
| 51 | MANA | Applications | 16.4 | 15.8 | 1.12 | 0.34 | -0.16 | 0.18 | 1.69 | 23.0 | 45.9 | 91.9 | 183.7 | Kraken Futures | 962 |  |  |
| 52 | CVX | venue: DeFi | 10.9 ! | 51.5 | 0.81 | 0.19 | +0.30 | 0.49 | 1.68 | 1.4* | 2.7* | 5.5 | 11.0 | Kraken Futures | 962 |  |  |
| 53 | LDO | Decentralised finance | 23.0 | 15.1 | 0.97 | 0.35 | -0.02 | 0.33 | 1.67 | 5.7 | 11.3 | 22.6 | 45.3 | Kraken Futures | 962 |  | portfolio25 |
| 54 | UNI | Decentralised finance | 31.5 ! | 5.1 | 0.89 | 0.42 | -0.01 | 0.41 | 1.66 | 2.8* | 5.6 | 11.2 | 22.5 | Kraken Futures | 962 |  | final7 |
| 55 | APT | venue: Layer 1 | 25.2 ! | 8.6 | 1.00 | 0.37 | -0.07 | 0.30 | 1.64 | 30.8 | 61.6 | 123.2 | 246.3 | Kraken Futures | 962 |  |  |
| 56 | ARB | venue: Layer 2 | 29.6 ! | 10.6 | 0.95 | 0.37 | -0.02 | 0.35 | 1.63 | 10.2 | 20.5 | 40.9 | 81.9 | Kraken Futures | 962 |  |  |
| 57 | OP | venue: Layer 2 | 25.8 ! | 9.4 | 1.00 | 0.35 | -0.05 | 0.30 | 1.62 | 16.3 | 32.7 | 65.4 | 130.8 | Kraken Futures | 962 |  |  |
| 58 | ENS | venue: DeFi | 13.2 | 24.7 | 1.05 | 0.27 | -0.02 | 0.25 | 1.61 | 3.6 | 7.2 | 14.4 | 28.9 | Kraken Futures | 962 |  |  |
| 59 | ETC | venue: Layer 1 | 15.2 | 10.6 | 1.05 | 0.36 | -0.11 | 0.25 | 1.60 | 2.1* | 4.3 | 8.6 | 17.1 | Kraken Futures | 962 |  |  |
| 60 | FET | AI | 32.9 | 17.3 | 0.89 | 0.41 | +0.01 | 0.41 | 1.59 | 10.7 | 21.4 | 42.9 | 85.8 | Kraken Futures | 739 |  | final7 |
| 61 | DYDX | venue: DeFi | 27.6 | 22.8 | 0.90 | 0.35 | +0.05 | 0.40 | 1.59 | 18.5 | 37.1 | 74.2 | 148.3 | Kraken Futures | 962 |  |  |
| 62 | NEAR | Smart-contract platforms | 39.0 ! | 4.7 | 0.87 | 0.44 | -0.01 | 0.43 | 1.58 | 0.3* | 0.7* | 1.4* | 2.8* | Kraken Futures | 962 |  | portfolio25 |
| 63 | ADA | Smart-contract platforms | 27.2 ! | 5.4 | 0.86 | 0.46 | -0.02 | 0.44 | 1.57 | 7.3 | 14.6 | 29.3 | 58.6 | Kraken Futures | 962 |  | portfolio25 |
| 64 | RSR | venue: DeFi | 8.6 ! | 19.2 | 0.85 | 0.20 | +0.25 | 0.45 | 1.56 | 940.6 | 1881.3 | 3762.6 | 7525.1 | Binance | 803 |  |  |
| 65 | BNB | venue: Layer 1 | 13.1 ! | 5.8 | 0.82 | 0.45 | +0.03 | 0.48 | 1.55 | 0.2* | 0.4* | 0.8* | 1.6* | Binance | 962 | exchange token |  |
| 66 | CRV | Decentralised finance | 30.0 | 15.6 | 0.87 | 0.44 | -0.01 | 0.43 | 1.54 | 7.0 | 14.1 | 28.1 | 56.2 | Kraken Futures | 962 |  | portfolio25 |
| 67 | GALA | venue: Gaming | 25.2 | 16.4 | 1.01 | 0.36 | -0.07 | 0.29 | 1.53 | 728.1 | 1456.2 | 2912.5 | 5824.9 | Kraken Futures | 962 |  |  |
| 68 | INJ | Decentralised finance | 33.7 ! | 7.6 | 0.90 | 0.42 | -0.02 | 0.40 | 1.53 | 1.7* | 3.3 | 6.7 | 13.3 | Kraken Futures | 962 |  | portfolio25 |
| 69 | XRP | Payments / store of value | 22.3 ! | 1.3 | 0.82 | 0.47 | +0.01 | 0.48 | 1.52 | 1.1* | 2.2* | 4.4 | 8.7 | Kraken Futures | 962 |  | portfolio25 |
| 70 | DOT | Smart-contract platforms | 27.1 ! | 5.8 | 0.94 | 0.42 | -0.06 | 0.36 | 1.51 | 16.4 | 32.9 | 65.7 | 131.4 | Kraken Futures | 962 |  | portfolio25 |
| 71 | SHIB | Meme | 19.1 | 12.2 | 0.96 | 0.40 | -0.06 | 0.34 | 1.50 | 255.6 | 511.1 | 1022.3 | 2044.5 | Binance | 962 |  | final7 |
| 72 | LTC | Payments / store of value | 20.0 ! | 8.6 | 0.81 | 0.50 | -0.01 | 0.49 | 1.50 | 2.4* | 4.7 | 9.5 | 19.0 | Kraken Futures | 962 |  | portfolio25 |
| 73 | AVAX | Smart-contract platforms | 23.6 ! | 5.3 | 0.89 | 0.43 | -0.03 | 0.41 | 1.49 | 14.5 | 29.0 | 57.9 | 115.8 | Kraken Futures | 962 |  | portfolio25 |
| 74 | SOL | Smart-contract platforms | 23.8 ! | 3.3 | 0.80 | 0.50 | +0.00 | 0.50 | 1.48 | 1.3* | 2.7* | 5.3 | 10.7 | Kraken Futures | 962 |  | final7 |
| 75 | BTC | Payments / store of value | 15.9 ! | 1.3 | 0.74 | 0.51 | +0.05 | 0.56 | 1.47 | 0.2* | 0.3* | 0.7* | 1.3* | Kraken Futures | 962 |  | portfolio25 |
| 76 | ETH | Smart-contract platforms | 20.6 ! | 0.7 | 0.80 | 0.46 | +0.04 | 0.50 | 1.46 | 0.5* | 1.1* | 2.2* | 4.3 | Kraken Futures | 962 |  | portfolio25 |
| 77 | DOGE | Meme | 23.3 ! | 4.1 | 0.82 | 0.46 | +0.02 | 0.48 | 1.45 | 15.8 | 31.6 | 63.1 | 126.3 | Kraken Futures | 962 |  | portfolio25 |
| 78 | LINK | Data / infrastructure | 22.8 ! | 2.7 | 0.79 | 0.51 | +0.01 | 0.51 | 1.45 | 1.0* | 2.0* | 4.1 | 8.2 | Kraken Futures | 962 |  | final7 |
| 79 | USDT | venue: Stablecoin | 0.2 ! | 1.0 | -1.41 | 6.36 | -3.66 | 2.71 | 1.42 | 0.8* | 1.5* | 3.0 | 6.0 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |
| 80 | EUR | venue: Forex | 0.2 ! | 25.3 | -2.18 | 1.36 | +2.11 | 3.48 | 1.38 | 0.7* | 1.4* | 2.7* | 5.5 | Binance | 598 |  |  |
| 81 | USDC | venue: Stablecoin | 0.1 ! | 7.0 | -2.73 | 7.23 | -3.20 | 4.03 | 1.33 | 0.7* | 1.5* | 2.9* | 5.9 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |

### EXTRA (ours): order-book spread, 250 USD order's slippage (81 coins; score peaks at rank 8)

| rank | coin | category | spread CS bp | spread book bp | net | trade cost | funding | cost | score | u250 | u500 | u1000 | u2000 | source | warm-up d | risk | v8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | AXS | venue: Gaming | 24.0 | 15.5 | 1.54 | 0.21 | -0.45 | -0.24 | 1.54 | 1147.5 | 2295.1 | 4590.2 | 9180.4 | Kraken Futures | 962 |  |  |
| 2 | DEXE | venue: AI | 28.5 | 42.6 | 1.54 | 0.23 | -0.47 | -0.24 | 2.02 | 316.1 | 632.1 | 1264.3 | 2528.5 | Binance | 460 |  |  |
| 3 | MOVR | venue: Web3 | 18.0 | 23.9 | 1.28 | 0.17 | -0.15 | 0.02 | 2.09 | 296.5 | 592.9 | 1185.8 | 2371.6 | Binance | 936 |  |  |
| 4 | ZEC | Privacy | 45.5 ! | 10.9 | 1.16 | 0.15 | -0.01 | 0.14 | 2.12 | 2.0* | 4.0 | 7.9 | 15.8 | Kraken Futures | 962 | privacy | portfolio25 |
| 5 | SYN | venue: Layer 2 | 36.8 | 30.6 | 1.10 | 0.18 | +0.02 | 0.20 | 2.15 | 181.8 | 363.6 | 727.2 | 1454.3 | Binance | 837 |  |  |
| 6 | PAXG | venue: Stablecoin | 6.4 ! | 1.3 | 0.74 | 0.36 | +0.20 | 0.56 | 2.19 | 2.7* | 5.3 | 10.6 | 21.2 | Binance | 962 | stablecoin / tokenised gold (venue category) |  |
| 7 | LPT | venue: Community | 13.6 | 25.4 | 1.30 | 0.43 | -0.43 | 0.00 | 2.22 | 93.6 | 187.2 | 374.5 | 748.9 | Kraken Futures | 962 |  |  |
| 8 **peak** | CTSI | venue: DeFi | 9.6 ! | 48.6 | 1.32 | 0.47 | -0.49 | -0.02 | 2.23 | 449.9 | 899.8 | 1799.5 | 3599.0 | Binance | 922 |  |  |
| 9 | QNT | venue: DeFi | 18.3 ! | 5.2 | 1.13 | 0.12 | +0.05 | 0.17 | 2.22 | 5.7 | 11.4 | 22.7 | 45.5 | Kraken Futures | 962 |  |  |
| 10 | DASH | Privacy | 33.5 ! | 6.7 | 1.20 | 0.13 | -0.03 | 0.10 | 2.21 | 2.0* | 4.0 | 8.0 | 16.0 | Kraken Futures | 962 | privacy | final7 |
| 11 | ALICE | venue: Gaming | 9.5 ! | 41.1 | 1.21 | 0.37 | -0.28 | 0.09 | 2.19 | 67.3 | 134.6 | 269.2 | 538.3 | Kraken Futures | 962 |  |  |
| 12 | TRX | Smart-contract platforms | 5.6 | 6.8 | 0.96 | 0.58 | -0.24 | 0.34 | 2.17 | 18.7 | 37.4 | 74.8 | 149.6 | Kraken Futures | 962 |  | portfolio25 |
| 13 | RAY | venue: DeFi | 17.2 | 9.3 | 1.33 | 0.18 | -0.21 | -0.03 | 2.15 | 3.8 | 7.7 | 15.4 | 30.7 | Binance | 774 |  |  |
| 14 | BICO | venue: Web3 | 19.6 ! | 52.4 | 1.12 | 0.33 | -0.15 | 0.18 | 2.13 | 557.5 | 1114.9 | 2229.9 | 4459.8 | Binance | 950 |  |  |
| 15 | TRB | venue: DeFi | 5.9 ! | 17.7 | 1.35 | 0.29 | -0.34 | -0.05 | 2.11 | 35.0 | 70.0 | 140.0 | 280.0 | Binance | 899 |  |  |
| 16 | XMR | Privacy | 31.8 | 26.4 | 0.78 | 0.39 | +0.13 | 0.52 | 2.08 | 1.2* | 2.4* | 4.8 | 9.5 | Kraken Futures | 962 | privacy | portfolio25 |
| 17 | TLM | venue: Gaming | 16.2 ! | 40.8 | 1.12 | 0.33 | -0.15 | 0.18 | 2.06 | 475.9 | 951.7 | 1903.4 | 3806.9 | Binance | 915 |  |  |
| 18 | QTUM | venue: DeFi | 5.0 ! | 17.6 | 1.20 | 0.39 | -0.29 | 0.10 | 2.03 | 5.8 | 11.6 | 23.3 | 46.6 | Kraken Futures | 962 |  |  |
| 19 | CFX | venue: Web3 | 7.8 ! | 33.2 | 1.04 | 0.48 | -0.22 | 0.26 | 2.01 | 115.3 | 230.7 | 461.3 | 922.6 | Binance | 962 |  |  |
| 20 | COMP | venue: DeFi | 12.1 | 17.4 | 1.20 | 0.33 | -0.23 | 0.10 | 1.99 | 2.6* | 5.2 | 10.4 | 20.7 | Kraken Futures | 962 |  |  |
| 21 | BCH | Payments / store of value | 21.0 ! | 3.8 | 1.08 | 0.23 | -0.01 | 0.22 | 1.96 | 1.5* | 3.0 | 6.1 | 12.2 | Kraken Futures | 962 |  | portfolio25 |
| 22 | XLM | Payments / store of value | 24.6 ! | 10.6 | 1.07 | 0.24 | -0.02 | 0.23 | 1.95 | 22.0 | 44.0 | 88.0 | 176.0 | Kraken Futures | 962 |  | final7 |
| 23 | ICP | venue: Layer 1 | 27.5 ! | 12.4 | 1.16 | 0.23 | -0.09 | 0.14 | 1.93 | 16.0 | 32.0 | 63.9 | 127.9 | Kraken Futures | 962 |  |  |
| 24 | BAT | Applications | 12.5 ! | 29.1 | 1.09 | 0.35 | -0.14 | 0.21 | 1.91 | 40.1 | 80.2 | 160.3 | 320.6 | Kraken Futures | 962 |  |  |
| 25 | SAND | venue: Gaming | 19.1 | 21.2 | 1.25 | 0.29 | -0.24 | 0.05 | 1.89 | 83.9 | 167.8 | 335.6 | 671.3 | Kraken Futures | 962 |  |  |
| 26 | FIL | Data / infrastructure | 28.2 ! | 7.4 | 1.16 | 0.20 | -0.06 | 0.14 | 1.87 | 56.0 | 111.9 | 223.8 | 447.6 | Kraken Futures | 962 |  | portfolio25 |
| 27 | UNI | Decentralised finance | 31.5 ! | 5.1 | 1.16 | 0.15 | -0.01 | 0.14 | 1.86 | 5.6 | 11.2 | 22.5 | 44.9 | Kraken Futures | 962 |  | final7 |
| 28 | SUPER | venue: DeFi | 6.4 ! | 46.8 | 1.15 | 0.64 | -0.49 | 0.15 | 1.84 | 21.1 | 42.3 | 84.5 | 169.0 | Binance | 956 |  |  |
| 29 | ROSE | venue: AI | 6.9 ! | 23.3 | 1.14 | 0.30 | -0.14 | 0.16 | 1.83 | 598.1 | 1196.3 | 2392.5 | 4785.1 | Binance | 772 |  |  |
| 30 | ALGO | Smart-contract platforms | 23.6 | 12.5 | 1.12 | 0.26 | -0.08 | 0.18 | 1.82 | 17.7 | 35.3 | 70.7 | 141.3 | Kraken Futures | 962 |  | portfolio25 |
| 31 | ZEN | venue: DeFi | 17.2 | 33.0 | 0.92 | 0.43 | -0.04 | 0.38 | 1.80 | 5.8 | 11.5 | 23.0 | 46.0 | Binance | 732 | privacy |  |
| 32 | C98 | venue: DeFi | 6.5 ! | 42.9 | 0.99 | 0.53 | -0.22 | 0.31 | 1.79 | 266.0 | 531.9 | 1063.8 | 2127.7 | Binance | 928 |  |  |
| 33 | AAVE | Decentralised finance | 27.4 ! | 5.9 | 1.14 | 0.17 | -0.02 | 0.16 | 1.78 | 2.1* | 4.3 | 8.5 | 17.1 | Kraken Futures | 962 |  | portfolio25 |
| 34 | NEAR | Smart-contract platforms | 39.0 ! | 4.7 | 1.18 | 0.14 | -0.01 | 0.12 | 1.77 | 0.6* | 1.3* | 2.5* | 5.1 | Kraken Futures | 962 |  | portfolio25 |
| 35 | CAKE | venue: DeFi | 4.0 ! | 24.3 | 1.03 | 0.50 | -0.23 | 0.27 | 1.76 | 1.3* | 2.6* | 5.2 | 10.3 | Binance | 748 |  |  |
| 36 | HBAR | venue: Layer 1 | 19.5 | 10.1 | 1.05 | 0.27 | -0.01 | 0.25 | 1.75 | 33.2 | 66.3 | 132.7 | 265.3 | Binance | 895 |  |  |
| 37 | ADA | Smart-contract platforms | 27.2 ! | 5.4 | 1.13 | 0.19 | -0.02 | 0.17 | 1.74 | 12.5 | 24.9 | 49.9 | 99.7 | Kraken Futures | 962 |  | portfolio25 |
| 38 | XRP | Payments / store of value | 22.3 ! | 1.3 | 1.11 | 0.18 | +0.01 | 0.19 | 1.73 | 2.0* | 4.0 | 7.9 | 15.9 | Kraken Futures | 962 |  | portfolio25 |
| 39 | FLOW | venue: Layer 1 | 13.4 ! | 81.6 | 0.88 | 0.79 | -0.37 | 0.42 | 1.72 | 124.2 | 248.3 | 496.7 | 993.3 | Kraken Futures | 962 |  |  |
| 40 | INJ | Decentralised finance | 33.7 ! | 7.6 | 1.15 | 0.17 | -0.02 | 0.15 | 1.71 | 2.8* | 5.7 | 11.3 | 22.6 | Kraken Futures | 962 |  | portfolio25 |
| 41 | APT | venue: Layer 1 | 25.2 ! | 8.6 | 1.18 | 0.19 | -0.07 | 0.12 | 1.70 | 41.3 | 82.6 | 165.2 | 330.4 | Kraken Futures | 962 |  |  |
| 42 | ARB | venue: Layer 2 | 29.6 ! | 10.6 | 1.13 | 0.19 | -0.02 | 0.17 | 1.69 | 13.6 | 27.3 | 54.6 | 109.1 | Kraken Futures | 962 |  |  |
| 43 | DOT | Smart-contract platforms | 27.1 ! | 5.8 | 1.18 | 0.18 | -0.06 | 0.12 | 1.68 | 26.7 | 53.5 | 107.0 | 214.0 | Kraken Futures | 962 |  | portfolio25 |
| 44 | JASMY | venue: Web3 | 22.9 | 21.7 | 1.06 | 0.34 | -0.10 | 0.24 | 1.67 | 487.8 | 975.6 | 1951.1 | 3902.3 | Kraken Futures | 962 |  |  |
| 45 | OP | venue: Layer 2 | 25.8 ! | 9.4 | 1.15 | 0.19 | -0.05 | 0.15 | 1.66 | 20.7 | 41.4 | 82.8 | 165.6 | Kraken Futures | 962 |  |  |
| 46 | SOL | Smart-contract platforms | 23.8 ! | 3.3 | 1.10 | 0.20 | +0.00 | 0.20 | 1.65 | 2.1* | 4.3 | 8.6 | 17.2 | Kraken Futures | 962 |  | final7 |
| 47 | BTC | Payments / store of value | 15.9 ! | 1.3 | 1.03 | 0.22 | +0.05 | 0.27 | 1.64 | 0.3* | 0.5* | 1.1* | 2.1* | Kraken Futures | 962 |  | portfolio25 |
| 48 | CRV | Decentralised finance | 30.0 | 15.6 | 1.03 | 0.28 | -0.01 | 0.27 | 1.63 | 9.7 | 19.3 | 38.7 | 77.3 | Kraken Futures | 962 |  | portfolio25 |
| 49 | FET | AI | 32.9 | 17.3 | 1.03 | 0.26 | +0.01 | 0.27 | 1.62 | 13.1 | 26.3 | 52.5 | 105.0 | Kraken Futures | 739 |  | final7 |
| 50 | CHZ | venue: Community | 21.6 | 29.7 | 1.03 | 0.42 | -0.15 | 0.27 | 1.61 | 168.0 | 336.0 | 672.1 | 1344.1 | Kraken Futures | 962 |  |  |
| 51 | LDO | Decentralised finance | 23.0 | 15.1 | 1.05 | 0.26 | -0.02 | 0.25 | 1.61 | 5.9 | 11.8 | 23.5 | 47.0 | Kraken Futures | 962 |  | portfolio25 |
| 52 | AVAX | Smart-contract platforms | 23.6 ! | 5.3 | 1.13 | 0.20 | -0.03 | 0.17 | 1.60 | 20.3 | 40.6 | 81.3 | 162.6 | Kraken Futures | 962 |  | portfolio25 |
| 53 | ETH | Smart-contract platforms | 20.6 ! | 0.7 | 1.10 | 0.16 | +0.04 | 0.20 | 1.59 | 0.8* | 1.5* | 3.1 | 6.2 | Kraken Futures | 962 |  | portfolio25 |
| 54 | STX | venue: DeFi | 18.3 | 26.9 | 1.04 | 0.37 | -0.11 | 0.26 | 1.58 | 5.2 | 10.4 | 20.7 | 41.4 | Kraken Futures | 962 |  |  |
| 55 | BNB | venue: Layer 1 | 13.1 ! | 5.8 | 0.96 | 0.31 | +0.03 | 0.34 | 1.58 | 0.2* | 0.5* | 1.0* | 1.9* | Binance | 962 | exchange token |  |
| 56 | SNX | venue: DeFi | 16.4 ! | 43.8 | 0.86 | 0.59 | -0.15 | 0.44 | 1.57 | 9.3 | 18.6 | 37.2 | 74.4 | Kraken Futures | 962 |  |  |
| 57 | YFI | venue: DeFi | 5.5 ! | 63.7 | 0.84 | 0.84 | -0.38 | 0.46 | 1.56 | 7.4 | 14.8 | 29.5 | 59.0 | Kraken Futures | 962 |  |  |
| 58 | MANA | Applications | 16.4 | 15.8 | 1.12 | 0.34 | -0.16 | 0.18 | 1.56 | 20.2 | 40.4 | 80.8 | 161.6 | Kraken Futures | 962 |  |  |
| 59 | LTC | Payments / store of value | 20.0 ! | 8.6 | 1.00 | 0.31 | -0.01 | 0.30 | 1.55 | 2.9* | 5.8 | 11.6 | 23.1 | Kraken Futures | 962 |  | portfolio25 |
| 60 | ETC | venue: Layer 1 | 15.2 | 10.6 | 1.12 | 0.29 | -0.11 | 0.18 | 1.54 | 2.1* | 4.2 | 8.4 | 16.8 | Kraken Futures | 962 |  |  |
| 61 | LINK | Data / infrastructure | 22.8 ! | 2.7 | 1.07 | 0.22 | +0.01 | 0.23 | 1.54 | 1.3* | 2.6* | 5.2 | 10.4 | Kraken Futures | 962 |  | final7 |
| 62 | GRT | Data / infrastructure | 15.3 | 20.2 | 1.08 | 0.41 | -0.19 | 0.22 | 1.53 | 64.8 | 129.5 | 259.0 | 518.0 | Kraken Futures | 962 |  | portfolio25 |
| 63 | DOGE | Meme | 23.3 ! | 4.1 | 1.09 | 0.20 | +0.02 | 0.21 | 1.52 | 19.3 | 38.6 | 77.2 | 154.3 | Kraken Futures | 962 |  | portfolio25 |
| 64 | XTZ | venue: Layer 1 | 16.9 ! | 35.5 | 0.89 | 0.56 | -0.15 | 0.41 | 1.52 | 4.7 | 9.4 | 18.8 | 37.7 | Kraken Futures | 962 |  |  |
| 65 | DYDX | venue: DeFi | 27.6 | 22.8 | 0.94 | 0.31 | +0.05 | 0.36 | 1.51 | 17.4 | 34.8 | 69.6 | 139.2 | Kraken Futures | 962 |  |  |
| 66 | ATOM | Smart-contract platforms | 21.8 | 28.7 | 0.95 | 0.53 | -0.18 | 0.35 | 1.51 | 8.6 | 17.2 | 34.4 | 68.8 | Kraken Futures | 962 |  | portfolio25 |
| 67 | SHIB | Meme | 19.1 | 12.2 | 1.06 | 0.31 | -0.06 | 0.24 | 1.50 | 270.8 | 541.6 | 1083.3 | 2166.6 | Binance | 962 |  | final7 |
| 68 | GALA | venue: Gaming | 25.2 | 16.4 | 1.07 | 0.30 | -0.07 | 0.23 | 1.49 | 717.4 | 1434.8 | 2869.6 | 5739.3 | Kraken Futures | 962 |  |  |
| 69 | EGLD | venue: Layer 1 | 13.4 ! | 32.7 | 0.89 | 0.48 | -0.08 | 0.41 | 1.49 | 47.0 | 93.9 | 187.8 | 375.6 | Kraken Futures | 962 |  |  |
| 70 | LUNA2 | venue: Layer 1 | 4.1 ! | 64.4 | 0.61 | 0.76 | -0.07 | 0.69 | 1.48 | 321.5 | 643.1 | 1286.2 | 2572.3 | Kraken Futures | 962 | algorithmic stablecoin ecosystem |  |
| 71 | IOTX | venue: DePIN | 4.4 ! | 26.1 | 0.72 | 0.42 | +0.16 | 0.58 | 1.47 | 43.7 | 87.5 | 174.9 | 349.9 | Binance | 717 |  |  |
| 72 | SUSHI | venue: DeFi | 19.0 ! | 40.6 | 0.84 | 0.54 | -0.08 | 0.46 | 1.46 | 6.7 | 13.4 | 26.8 | 53.6 | Kraken Futures | 962 |  |  |
| 73 | ENS | venue: DeFi | 13.2 | 24.7 | 0.91 | 0.41 | -0.02 | 0.39 | 1.46 | 2.9* | 5.7 | 11.5 | 22.9 | Kraken Futures | 962 |  |  |
| 74 | IMX | venue: Layer 2 | 13.7 ! | 35.1 | 0.83 | 0.49 | -0.02 | 0.47 | 1.45 | 10.8 | 21.7 | 43.3 | 86.7 | Kraken Futures | 962 |  |  |
| 75 | RUNE | venue: DeFi | 15.2 ! | 49.6 | 0.61 | 0.72 | -0.03 | 0.69 | 1.44 | 1.8* | 3.6 | 7.1 | 14.3 | Kraken Futures | 962 |  |  |
| 76 | RSR | venue: DeFi | 8.6 ! | 19.2 | 0.73 | 0.32 | +0.25 | 0.57 | 1.43 | 792.1 | 1584.2 | 3168.5 | 6337.0 | Binance | 803 |  |  |
| 77 | APE | venue: Community | 25.6 ! | 81.4 | 0.47 | 0.93 | -0.10 | 0.83 | 1.42 | 21.0 | 42.0 | 84.0 | 167.9 | Kraken Futures | 962 |  |  |
| 78 | CVX | venue: DeFi | 10.9 ! | 51.5 | 0.43 | 0.57 | +0.30 | 0.87 | 1.41 | 0.9* | 1.8* | 3.7 | 7.3 | Kraken Futures | 962 |  |  |
| 79 | USDT | venue: Stablecoin | 0.2 ! | 1.0 | -1.91 | 6.87 | -3.66 | 3.21 | 1.38 | 0.8* | 1.5* | 3.0 | 6.0 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |
| 80 | EUR | venue: Forex | 0.2 ! | 25.3 | -5.53 | 4.72 | +2.11 | 6.83 | 1.28 | 0.7* | 1.4* | 2.7* | 5.5 | Binance | 598 |  |  |
| 81 | USDC | venue: Stablecoin | 0.1 ! | 7.0 | -7.62 | 12.12 | -3.20 | 8.92 | 1.15 | 0.7* | 1.5* | 2.9* | 5.9 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |

