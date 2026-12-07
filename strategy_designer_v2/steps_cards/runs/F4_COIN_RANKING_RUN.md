# F4 coin ranking (2026-12-07): the inputs of topic 69 measured on every Kraken perpetual, and the ranking they give (third run: the operator's risk exclusions; the two earlier runs are kept below, superseded)

**The operator's decision on the risk flags (2026-12-07, relayed by the designer session):** exclude ZEC, DASH, XMR, ZEN, USDT,
USDC, BNB, LUNA2. Keep PAXG, un-flagged: it is tokenised gold, a different category, not a stablecoin. Everything else
unchanged from the second run: the book spreads (median of 12 rounds), funding as a cost only, T = 187, S = 1.3, σ,
correlations, units. 81 coins passing filters 1 and 2, minus the 8: **73 ranked**. The run file's method, filters, inputs
and expected outcomes are those of the second run (below).

## Expected outcomes (written before the third run)
| # | Outcome | What it would mean |
|---|---|---|
| Z1 | The score still peaks within the first 10 coins | the cut stays near, not sharp |
| Z2 | Without the privacy coins at the top, large coins (BTC, ETH, XRP) rank slightly higher than before | the privacy coins were taking the places of the diversifiers |
| Z3 | Units fall below 3 at 250 and 500 USD well inside the ranking, and rarely at 2,000 USD | the account sets the cut |

## Reading
(2026-12-07, evening Paris; `f4_coin_ranking/`: `ranking_slip250.csv` (main), `ranking_slip25.csv`, `inputs.csv`, `analysis.json`; the second run's files are in `second_run/`, the first's in `first_run/`)

**Said first: what is weak.** Unchanged from the second run: the book spread comes from 12 snapshots over 15 minutes of one calm afternoon; T = 187 is probably high for live; funding is one backward-looking year; PAXG keeps the venue's category label "Stablecoin" in the table (the operator's decision treats it as gold).

**Counts:** 195 listed; 81 pass filter 2; 8 excluded by the operator; **73 ranked**.

**Score:** peaks at **rank 6 (1.85)**. At rank 4: 1.73; at the peak: 1.85; at rank 15: 1.67 (-10 %); at rank 30: 1.50; at rank 73: 1.12.

**Units below 3 (first rank at which a coin has under 3 units per normal position):** 250 USD: rank 17 (NEAR; 11 coins under 3 in all); 500 USD: rank 17 (NEAR; 6 coins); 1,000 USD: rank 29 (BTC; only that coin); 2,000 USD: none of the 73. At the peak (6 coins) no coin is under 3 units at any account.

**Ranks:** BTC 29, ETH 37, SOL 30, XRP 19, DOGE 44, PAXG 5 (of 73). With the 25 USD slippage: same top 30, rank correlation 0.999, same peak.

**Outcome:** Z1 confirmed (peak at 6). Z2 confirmed in direction (BTC 35 -> 29, ETH 42 -> 37, SOL 33 -> 30, XRP 23 -> 19; DOGE 49 -> 44, ranks in a list of 73). Z3 confirmed: the units rule cuts first at 250 and 500 USD (rank 17), at 1,000 USD only on BTC, and not at all at 2,000 USD.

**Step back: what does it show, and what one change would a practitioner make?**
- The score's peak (6 coins) is much earlier than the units rule's cut (17 at 500 USD), so the account does not bind the choice: the score does. But the score is flat from rank 4 to 15 (1.73 to 1.67 at its lowest of the range, within 10 % of the peak), so 6 coins is a soft number. A practitioner would not trade 6 coins on the score alone; the cut is a decision for the operator between, say, 6 and 17.
- The first coin is UNI, then DEXE, SYN, QNT, PAXG: of these, DEXE and SYN have a venue history shorter than 962 days (warm-up 460 and 837 days; 9 of the first 30 coins are in that case), and PAXG is gold, not crypto. The v8 strategies were built and tested on crypto: checking that a coin like PAXG behaves like the others (its coin factor, a backtest) is untested.
- One change: take the first N coins (N set by the operator) that also have a full 962-day warm-up, so the live bot can run all the strategies on every coin. Not run here.

## The tables
Columns: `net` = 1.3 - cost; `trade cost` and `funding cost` are the parts of cost in Sharpe units per year (the signed funding value in brackets, not used); `u250` to `u2000` = units per normal position at that account at the coin's rank (a star: under 3); `CS bp (not used)` = the Corwin-Schultz estimate, for reading; `warm-up d` = days the venue's hourly history allows; `v8` = in v8's 25 or its 7 final coins.

### MAIN: the 8 excluded coins out, order-book spread (median of 12), 250 USD order's slippage, funding as a cost only (73 coins; score peaks at rank 6)

| rank | coin | category | spread book bp | CS bp (not used) | net | trade cost | funding cost (signed value) | cost | score | u250 | u500 | u1000 | u2000 | source | warm-up d | risk | v8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | UNI | Decentralised finance | 5.1 | 31.5 | 1.15 | 0.15 | 0.00 (-0.01) | 0.15 | 1.15 | 151.6 | 303.1 | 606.2 | 1212.5 | Kraken Futures | 962 |  | final7 |
| 2 | DEXE | venue: AI | 37.4 | 28.5 | 1.09 | 0.21 | 0.00 (-0.47) | 0.21 | 1.47 | 316.1 | 632.1 | 1264.3 | 2528.5 | Binance | 460 |  |  |
| 3 | SYN | venue: Layer 2 | 25.5 | 36.8 | 1.12 | 0.16 | 0.02 (+0.02) | 0.18 | 1.63 | 303.0 | 606.0 | 1211.9 | 2423.9 | Binance | 837 |  |  |
| 4 | QNT | venue: DeFi | 8.2 | 18.3 | 1.11 | 0.14 | 0.05 (+0.05) | 0.19 | 1.73 | 12.8 | 25.6 | 51.1 | 102.3 | Kraken Futures | 962 |  |  |
| 5 | PAXG | venue: Stablecoin | 2.7 | 6.4 | 0.70 | 0.40 | 0.20 (+0.20) | 0.60 | 1.80 | 3.2 | 6.4 | 12.7 | 25.5 | Binance | 962 |  |  |
| 6 **peak** | MOVR | venue: Web3 | 25.6 | 18.0 | 1.12 | 0.18 | 0.00 (-0.15) | 0.18 | 1.85 | 148.2 | 296.5 | 592.9 | 1185.8 | Binance | 936 |  |  |
| 7 | BCH | Payments / store of value | 6.2 | 21.0 | 1.11 | 0.19 | 0.00 (-0.01) | 0.19 | 1.83 | 4.6 | 9.1 | 18.3 | 36.6 | Kraken Futures | 962 |  | portfolio25 |
| 8 | BICO | venue: Web3 | 66.1 | 19.6 | 0.90 | 0.40 | 0.00 (-0.15) | 0.40 | 1.81 | 975.6 | 1951.2 | 3902.3 | 7804.6 | Binance | 950 |  |  |
| 9 | FIL | Data / infrastructure | 7.4 | 28.2 | 1.12 | 0.18 | 0.00 (-0.06) | 0.18 | 1.79 | 161.6 | 323.3 | 646.6 | 1293.1 | Kraken Futures | 962 |  | portfolio25 |
| 10 | RAY | venue: DeFi | 11.4 | 17.2 | 1.10 | 0.20 | 0.00 (-0.21) | 0.20 | 1.76 | 5.0 | 10.0 | 20.0 | 40.0 | Binance | 774 |  |  |
| 11 | ALICE | venue: Gaming | 36.4 | 9.5 | 0.96 | 0.34 | 0.00 (-0.28) | 0.34 | 1.75 | 67.3 | 134.6 | 269.2 | 538.3 | Kraken Futures | 962 |  |  |
| 12 | XLM | Payments / store of value | 10.7 | 24.6 | 1.06 | 0.24 | 0.00 (-0.02) | 0.24 | 1.73 | 40.3 | 80.7 | 161.4 | 322.7 | Kraken Futures | 962 |  | final7 |
| 13 | TRX | Smart-contract platforms | 5.7 | 5.6 | 0.76 | 0.54 | 0.00 (-0.24) | 0.54 | 1.71 | 17.3 | 34.5 | 69.0 | 138.1 | Kraken Futures | 962 |  | portfolio25 |
| 14 | ICP | venue: Layer 1 | 12.4 | 27.5 | 1.07 | 0.23 | 0.00 (-0.09) | 0.23 | 1.69 | 26.3 | 52.5 | 105.0 | 210.1 | Kraken Futures | 962 |  |  |
| 15 | AAVE | Decentralised finance | 5.9 | 27.4 | 1.13 | 0.17 | 0.00 (-0.02) | 0.17 | 1.67 | 4.7 | 9.4 | 18.8 | 37.6 | Kraken Futures | 962 |  | portfolio25 |
| 16 | CTSI | venue: DeFi | 48.6 | 9.6 | 0.83 | 0.47 | 0.00 (-0.49) | 0.47 | 1.66 | 224.9 | 449.9 | 899.8 | 1799.5 | Binance | 922 |  |  |
| 17 | NEAR | Smart-contract platforms | 9.1 | 39.0 | 1.13 | 0.17 | 0.00 (-0.01) | 0.17 | 1.64 | 1.3* | 2.5* | 5.1 | 10.2 | Kraken Futures | 962 |  | portfolio25 |
| 18 | CFX | venue: Web3 | 26.0 | 7.8 | 0.90 | 0.40 | 0.00 (-0.22) | 0.40 | 1.63 | 121.7 | 243.5 | 486.9 | 973.9 | Binance | 962 |  |  |
| 19 | XRP | Payments / store of value | 2.5 | 22.3 | 1.11 | 0.19 | 0.01 (+0.01) | 0.19 | 1.61 | 4.0 | 7.9 | 15.9 | 31.8 | Kraken Futures | 962 |  | portfolio25 |
| 20 | BAT | Applications | 29.2 | 12.5 | 0.94 | 0.36 | 0.00 (-0.14) | 0.36 | 1.60 | 48.1 | 96.2 | 192.4 | 384.7 | Kraken Futures | 962 |  |  |
| 21 | FET | AI | 9.8 | 32.9 | 1.11 | 0.19 | 0.01 (+0.01) | 0.19 | 1.58 | 30.6 | 61.3 | 122.5 | 245.0 | Kraken Futures | 739 |  | final7 |
| 22 | ARB | venue: Layer 2 | 8.7 | 29.6 | 1.12 | 0.18 | 0.00 (-0.02) | 0.18 | 1.57 | 26.0 | 52.1 | 104.2 | 208.4 | Kraken Futures | 962 |  |  |
| 23 | ADA | Smart-contract platforms | 5.8 | 27.2 | 1.10 | 0.20 | 0.00 (-0.02) | 0.20 | 1.56 | 20.1 | 40.1 | 80.2 | 160.4 | Kraken Futures | 962 |  | portfolio25 |
| 24 | AXS | venue: Gaming | 27.1 | 24.0 | 1.00 | 0.30 | 0.00 (-0.45) | 0.30 | 1.55 | 47.8 | 95.6 | 191.3 | 382.5 | Kraken Futures | 962 |  |  |
| 25 | HBAR | venue: Layer 1 | 13.1 | 19.5 | 1.00 | 0.30 | 0.00 (-0.01) | 0.30 | 1.54 | 47.8 | 95.5 | 191.0 | 382.0 | Binance | 895 |  |  |
| 26 | INJ | Decentralised finance | 8.6 | 33.7 | 1.12 | 0.18 | 0.00 (-0.02) | 0.18 | 1.53 | 4.3 | 8.7 | 17.4 | 34.8 | Kraken Futures | 962 |  | portfolio25 |
| 27 | ROSE | venue: AI | 23.5 | 6.9 | 0.99 | 0.31 | 0.00 (-0.14) | 0.31 | 1.52 | 642.4 | 1284.9 | 2569.8 | 5139.5 | Binance | 772 |  |  |
| 28 | LDO | Decentralised finance | 10.1 | 23.0 | 1.09 | 0.21 | 0.00 (-0.02) | 0.21 | 1.51 | 10.7 | 21.4 | 42.8 | 85.7 | Kraken Futures | 962 |  | portfolio25 |
| 29 | BTC | Payments / store of value | 0.6 | 15.9 | 1.04 | 0.21 | 0.05 (+0.05) | 0.26 | 1.50 | 0.4* | 0.9* | 1.7* | 3.5 | Kraken Futures | 962 |  | portfolio25 |
| 30 | SOL | Smart-contract platforms | 3.3 | 23.8 | 1.10 | 0.20 | 0.00 (+0.00) | 0.20 | 1.50 | 3.3 | 6.6 | 13.2 | 26.3 | Kraken Futures | 962 |  | final7 |
| 31 | APT | venue: Layer 1 | 8.6 | 25.2 | 1.11 | 0.19 | 0.00 (-0.07) | 0.19 | 1.49 | 54.6 | 109.2 | 218.5 | 437.0 | Kraken Futures | 962 |  |  |
| 32 | DOT | Smart-contract platforms | 5.8 | 27.1 | 1.12 | 0.18 | 0.00 (-0.06) | 0.18 | 1.48 | 35.9 | 71.9 | 143.7 | 287.5 | Kraken Futures | 962 |  | portfolio25 |
| 33 | COMP | venue: DeFi | 21.5 | 12.1 | 0.92 | 0.38 | 0.00 (-0.23) | 0.38 | 1.47 | 1.6* | 3.1 | 6.3 | 12.6 | Kraken Futures | 962 |  |  |
| 34 | CRV | Decentralised finance | 15.7 | 30.0 | 1.02 | 0.28 | 0.00 (-0.01) | 0.28 | 1.46 | 13.6 | 27.3 | 54.6 | 109.1 | Kraken Futures | 962 |  | portfolio25 |
| 35 | LTC | Payments / store of value | 5.8 | 20.0 | 1.04 | 0.26 | 0.00 (-0.01) | 0.26 | 1.46 | 4.9 | 9.7 | 19.5 | 39.0 | Kraken Futures | 962 |  | portfolio25 |
| 36 | OP | venue: Layer 2 | 11.0 | 25.8 | 1.09 | 0.21 | 0.00 (-0.05) | 0.21 | 1.45 | 25.9 | 51.8 | 103.5 | 207.1 | Kraken Futures | 962 |  |  |
| 37 | ETH | Smart-contract platforms | 0.7 | 20.6 | 1.10 | 0.16 | 0.04 (+0.04) | 0.20 | 1.45 | 1.1* | 2.2* | 4.4 | 8.8 | Kraken Futures | 962 |  | portfolio25 |
| 38 | SAND | venue: Gaming | 21.3 | 19.1 | 1.01 | 0.29 | 0.00 (-0.24) | 0.29 | 1.44 | 55.2 | 110.4 | 220.8 | 441.6 | Kraken Futures | 962 |  |  |
| 39 | TRB | venue: DeFi | 26.7 | 5.9 | 0.92 | 0.38 | 0.00 (-0.34) | 0.38 | 1.43 | 13.5 | 26.9 | 53.9 | 107.7 | Binance | 899 |  |  |
| 40 | C98 | venue: DeFi | 43.0 | 6.5 | 0.82 | 0.48 | 0.00 (-0.22) | 0.48 | 1.43 | 212.8 | 425.5 | 851.1 | 1702.2 | Binance | 928 |  |  |
| 41 | ALGO | Smart-contract platforms | 20.6 | 23.6 | 0.95 | 0.35 | 0.00 (-0.08) | 0.35 | 1.42 | 12.9 | 25.9 | 51.7 | 103.4 | Kraken Futures | 962 |  | portfolio25 |
| 42 | QTUM | venue: DeFi | 19.5 | 5.0 | 0.89 | 0.41 | 0.00 (-0.29) | 0.41 | 1.42 | 2.5* | 5.0 | 10.0 | 20.0 | Kraken Futures | 962 |  |  |
| 43 | AVAX | Smart-contract platforms | 6.2 | 23.6 | 1.09 | 0.21 | 0.00 (-0.03) | 0.21 | 1.41 | 24.6 | 49.1 | 98.3 | 196.6 | Kraken Futures | 962 |  | portfolio25 |
| 44 | DOGE | Meme | 2.1 | 23.3 | 1.12 | 0.17 | 0.02 (+0.02) | 0.18 | 1.41 | 27.6 | 55.2 | 110.5 | 221.0 | Kraken Futures | 962 |  | portfolio25 |
| 45 | DYDX | venue: DeFi | 17.2 | 27.6 | 0.99 | 0.27 | 0.05 (+0.05) | 0.31 | 1.40 | 25.1 | 50.3 | 100.5 | 201.1 | Kraken Futures | 962 |  |  |
| 46 | LINK | Data / infrastructure | 4.7 | 22.8 | 1.08 | 0.21 | 0.01 (+0.01) | 0.22 | 1.40 | 1.7* | 3.5 | 6.9 | 13.8 | Kraken Futures | 962 |  | final7 |
| 47 | CAKE | venue: DeFi | 22.0 | 4.0 | 0.83 | 0.47 | 0.00 (-0.23) | 0.47 | 1.39 | 1.0* | 1.9* | 3.8 | 7.7 | Binance | 748 |  |  |
| 48 | TLM | venue: Gaming | 81.7 | 16.2 | 0.70 | 0.60 | 0.00 (-0.15) | 0.60 | 1.39 | 168.5 | 337.1 | 674.1 | 1348.3 | Binance | 915 |  |  |
| 49 | SHIB | Meme | 6.1 | 19.1 | 1.06 | 0.24 | 0.00 (-0.06) | 0.24 | 1.38 | 370.3 | 740.6 | 1481.2 | 2962.4 | Binance | 962 |  | final7 |
| 50 | JASMY | venue: Web3 | 25.3 | 22.9 | 0.92 | 0.38 | 0.00 (-0.10) | 0.38 | 1.38 | 429.3 | 858.5 | 1717.0 | 3434.0 | Kraken Futures | 962 |  |  |
| 51 | FLOW | venue: Layer 1 | 57.6 | 13.4 | 0.72 | 0.58 | 0.00 (-0.37) | 0.58 | 1.37 | 95.0 | 189.9 | 379.8 | 759.6 | Kraken Futures | 962 |  |  |
| 52 | GALA | venue: Gaming | 16.5 | 25.2 | 1.00 | 0.30 | 0.00 (-0.07) | 0.30 | 1.37 | 938.2 | 1876.3 | 3752.6 | 7505.2 | Kraken Futures | 962 |  |  |
| 53 | XTZ | venue: Layer 1 | 30.6 | 16.9 | 0.80 | 0.50 | 0.00 (-0.15) | 0.50 | 1.36 | 5.7 | 11.4 | 22.8 | 45.5 | Kraken Futures | 962 |  |  |
| 54 | ETC | venue: Layer 1 | 12.8 | 15.2 | 0.98 | 0.32 | 0.00 (-0.11) | 0.32 | 1.35 | 2.3* | 4.7 | 9.4 | 18.7 | Kraken Futures | 962 |  |  |
| 55 | STX | venue: DeFi | 33.0 | 18.3 | 0.87 | 0.43 | 0.00 (-0.11) | 0.43 | 1.35 | 5.1 | 10.2 | 20.3 | 40.7 | Kraken Futures | 962 |  |  |
| 56 | MANA | Applications | 16.7 | 16.4 | 0.92 | 0.38 | 0.00 (-0.16) | 0.38 | 1.34 | 20.9 | 41.8 | 83.7 | 167.3 | Kraken Futures | 962 |  |  |
| 57 | ATOM | Smart-contract platforms | 24.1 | 21.8 | 0.83 | 0.47 | 0.00 (-0.18) | 0.47 | 1.33 | 10.0 | 19.9 | 39.9 | 79.7 | Kraken Futures | 962 |  | portfolio25 |
| 58 | IOTX | venue: DePIN | 28.9 | 4.4 | 0.69 | 0.45 | 0.16 (+0.16) | 0.61 | 1.33 | 53.5 | 107.1 | 214.1 | 428.3 | Binance | 717 |  |  |
| 59 | CHZ | venue: Community | 38.1 | 21.6 | 0.79 | 0.51 | 0.00 (-0.15) | 0.51 | 1.32 | 142.4 | 284.8 | 569.5 | 1139.1 | Kraken Futures | 962 |  |  |
| 60 | LPT | venue: Community | 58.0 | 13.6 | 0.47 | 0.83 | 0.00 (-0.43) | 0.83 | 1.31 | 10.9 | 21.8 | 43.7 | 87.4 | Kraken Futures | 962 |  |  |
| 61 | EGLD | venue: Layer 1 | 35.5 | 13.4 | 0.79 | 0.51 | 0.00 (-0.08) | 0.51 | 1.31 | 53.1 | 106.2 | 212.4 | 424.9 | Kraken Futures | 962 |  |  |
| 62 | SUPER | venue: DeFi | 42.5 | 6.4 | 0.71 | 0.59 | 0.00 (-0.49) | 0.59 | 1.30 | 9.5 | 19.1 | 38.2 | 76.3 | Binance | 956 |  |  |
| 63 | SUSHI | venue: DeFi | 36.4 | 19.0 | 0.80 | 0.50 | 0.00 (-0.08) | 0.50 | 1.29 | 7.7 | 15.3 | 30.6 | 61.2 | Kraken Futures | 962 |  |  |
| 64 | RUNE | venue: DeFi | 47.4 | 15.2 | 0.60 | 0.70 | 0.00 (-0.03) | 0.70 | 1.29 | 2.1* | 4.2 | 8.4 | 16.7 | Kraken Futures | 962 |  |  |
| 65 | ENS | venue: DeFi | 28.3 | 13.2 | 0.85 | 0.45 | 0.00 (-0.02) | 0.45 | 1.28 | 3.2 | 6.4 | 12.9 | 25.8 | Kraken Futures | 962 |  |  |
| 66 | SNX | venue: DeFi | 52.7 | 16.4 | 0.61 | 0.69 | 0.00 (-0.15) | 0.69 | 1.27 | 7.9 | 15.8 | 31.6 | 63.1 | Kraken Futures | 962 |  |  |
| 67 | RSR | venue: DeFi | 23.4 | 8.6 | 0.69 | 0.36 | 0.25 (+0.25) | 0.61 | 1.27 | 898.5 | 1797.1 | 3594.1 | 7188.2 | Binance | 803 |  |  |
| 68 | GRT | Data / infrastructure | 37.3 | 15.3 | 0.77 | 0.53 | 0.00 (-0.19) | 0.53 | 1.26 | 59.0 | 118.1 | 236.1 | 472.3 | Kraken Futures | 962 |  | portfolio25 |
| 69 | IMX | venue: Layer 2 | 44.7 | 13.7 | 0.70 | 0.60 | 0.00 (-0.02) | 0.60 | 1.25 | 11.6 | 23.2 | 46.5 | 93.0 | Kraken Futures | 962 |  |  |
| 70 | YFI | venue: DeFi | 63.9 | 5.5 | 0.46 | 0.84 | 0.00 (-0.38) | 0.84 | 1.25 | 6.0 | 12.0 | 24.0 | 48.1 | Kraken Futures | 962 |  |  |
| 71 | APE | venue: Community | 81.2 | 25.6 | 0.37 | 0.93 | 0.00 (-0.10) | 0.93 | 1.23 | 22.8 | 45.5 | 91.1 | 182.1 | Kraken Futures | 962 |  |  |
| 72 | CVX | venue: DeFi | 68.8 | 10.9 | 0.26 | 0.74 | 0.30 (+0.30) | 1.04 | 1.22 | 1.0* | 2.0* | 4.0 | 7.9 | Kraken Futures | 962 |  |  |
| 73 | EUR | venue: Forex | 25.3 | 0.2 | -5.53 | 4.72 | 2.11 (+2.11) | 6.83 | 1.12 | 0.8* | 1.5* | 3.0 | 6.0 | Binance | 598 |  |  |

### Same with the 25 USD order's slippage (73 coins; score peaks at rank 6)

| rank | coin | category | spread book bp | CS bp (not used) | net | trade cost | funding cost (signed value) | cost | score | u250 | u500 | u1000 | u2000 | source | warm-up d | risk | v8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | UNI | Decentralised finance | 5.1 | 31.5 | 1.15 | 0.15 | 0.00 (-0.01) | 0.15 | 1.15 | 151.6 | 303.1 | 606.2 | 1212.5 | Kraken Futures | 962 |  | final7 |
| 2 | DEXE | venue: AI | 37.4 | 28.5 | 1.09 | 0.21 | 0.00 (-0.47) | 0.21 | 1.47 | 316.1 | 632.1 | 1264.3 | 2528.5 | Binance | 460 |  |  |
| 3 | SYN | venue: Layer 2 | 25.5 | 36.8 | 1.12 | 0.16 | 0.02 (+0.02) | 0.18 | 1.63 | 303.0 | 606.0 | 1211.9 | 2423.9 | Binance | 837 |  |  |
| 4 | QNT | venue: DeFi | 8.2 | 18.3 | 1.12 | 0.13 | 0.05 (+0.05) | 0.18 | 1.73 | 12.8 | 25.6 | 51.1 | 102.3 | Kraken Futures | 962 |  |  |
| 5 | PAXG | venue: Stablecoin | 2.7 | 6.4 | 0.70 | 0.40 | 0.20 (+0.20) | 0.60 | 1.80 | 3.2 | 6.4 | 12.7 | 25.5 | Binance | 962 |  |  |
| 6 **peak** | MOVR | venue: Web3 | 25.6 | 18.0 | 1.12 | 0.18 | 0.00 (-0.15) | 0.18 | 1.85 | 148.2 | 296.5 | 592.9 | 1185.8 | Binance | 936 |  |  |
| 7 | BCH | Payments / store of value | 6.2 | 21.0 | 1.11 | 0.19 | 0.00 (-0.01) | 0.19 | 1.83 | 4.6 | 9.1 | 18.3 | 36.6 | Kraken Futures | 962 |  | portfolio25 |
| 8 | BICO | venue: Web3 | 66.1 | 19.6 | 0.90 | 0.40 | 0.00 (-0.15) | 0.40 | 1.81 | 975.6 | 1951.2 | 3902.3 | 7804.6 | Binance | 950 |  |  |
| 9 | FIL | Data / infrastructure | 7.4 | 28.2 | 1.12 | 0.18 | 0.00 (-0.06) | 0.18 | 1.79 | 161.6 | 323.3 | 646.6 | 1293.1 | Kraken Futures | 962 |  | portfolio25 |
| 10 | RAY | venue: DeFi | 11.4 | 17.2 | 1.10 | 0.20 | 0.00 (-0.21) | 0.20 | 1.77 | 5.0 | 10.0 | 20.0 | 40.0 | Binance | 774 |  |  |
| 11 | ALICE | venue: Gaming | 36.4 | 9.5 | 0.96 | 0.34 | 0.00 (-0.28) | 0.34 | 1.75 | 67.3 | 134.6 | 269.2 | 538.3 | Kraken Futures | 962 |  |  |
| 12 | XLM | Payments / store of value | 10.7 | 24.6 | 1.06 | 0.24 | 0.00 (-0.02) | 0.24 | 1.73 | 40.3 | 80.7 | 161.4 | 322.7 | Kraken Futures | 962 |  | final7 |
| 13 | TRX | Smart-contract platforms | 5.7 | 5.6 | 0.76 | 0.54 | 0.00 (-0.24) | 0.54 | 1.71 | 17.3 | 34.5 | 69.0 | 138.1 | Kraken Futures | 962 |  | portfolio25 |
| 14 | ICP | venue: Layer 1 | 12.4 | 27.5 | 1.07 | 0.23 | 0.00 (-0.09) | 0.23 | 1.69 | 26.3 | 52.5 | 105.0 | 210.1 | Kraken Futures | 962 |  |  |
| 15 | AAVE | Decentralised finance | 5.9 | 27.4 | 1.13 | 0.17 | 0.00 (-0.02) | 0.17 | 1.67 | 4.7 | 9.4 | 18.8 | 37.6 | Kraken Futures | 962 |  | portfolio25 |
| 16 | CTSI | venue: DeFi | 48.6 | 9.6 | 0.83 | 0.47 | 0.00 (-0.49) | 0.47 | 1.66 | 224.9 | 449.9 | 899.8 | 1799.5 | Binance | 922 |  |  |
| 17 | NEAR | Smart-contract platforms | 9.1 | 39.0 | 1.13 | 0.17 | 0.00 (-0.01) | 0.17 | 1.64 | 1.3* | 2.5* | 5.1 | 10.2 | Kraken Futures | 962 |  | portfolio25 |
| 18 | CFX | venue: Web3 | 26.0 | 7.8 | 0.90 | 0.40 | 0.00 (-0.22) | 0.40 | 1.63 | 121.7 | 243.5 | 486.9 | 973.9 | Binance | 962 |  |  |
| 19 | XRP | Payments / store of value | 2.5 | 22.3 | 1.11 | 0.18 | 0.01 (+0.01) | 0.19 | 1.61 | 4.0 | 7.9 | 15.9 | 31.8 | Kraken Futures | 962 |  | portfolio25 |
| 20 | BAT | Applications | 29.2 | 12.5 | 0.95 | 0.35 | 0.00 (-0.14) | 0.35 | 1.60 | 48.1 | 96.2 | 192.4 | 384.7 | Kraken Futures | 962 |  |  |
| 21 | FET | AI | 9.8 | 32.9 | 1.11 | 0.19 | 0.01 (+0.01) | 0.19 | 1.58 | 30.6 | 61.3 | 122.5 | 245.0 | Kraken Futures | 739 |  | final7 |
| 22 | ARB | venue: Layer 2 | 8.7 | 29.6 | 1.12 | 0.18 | 0.00 (-0.02) | 0.18 | 1.57 | 26.0 | 52.1 | 104.2 | 208.4 | Kraken Futures | 962 |  |  |
| 23 | ADA | Smart-contract platforms | 5.8 | 27.2 | 1.10 | 0.20 | 0.00 (-0.02) | 0.20 | 1.56 | 20.1 | 40.1 | 80.2 | 160.4 | Kraken Futures | 962 |  | portfolio25 |
| 24 | AXS | venue: Gaming | 27.1 | 24.0 | 1.00 | 0.30 | 0.00 (-0.45) | 0.30 | 1.55 | 47.8 | 95.6 | 191.3 | 382.5 | Kraken Futures | 962 |  |  |
| 25 | HBAR | venue: Layer 1 | 13.1 | 19.5 | 1.00 | 0.30 | 0.00 (-0.01) | 0.30 | 1.54 | 47.8 | 95.5 | 191.0 | 382.0 | Binance | 895 |  |  |
| 26 | INJ | Decentralised finance | 8.6 | 33.7 | 1.12 | 0.18 | 0.00 (-0.02) | 0.18 | 1.53 | 4.3 | 8.7 | 17.4 | 34.8 | Kraken Futures | 962 |  | portfolio25 |
| 27 | ROSE | venue: AI | 23.5 | 6.9 | 0.99 | 0.31 | 0.00 (-0.14) | 0.31 | 1.52 | 642.4 | 1284.9 | 2569.8 | 5139.5 | Binance | 772 |  |  |
| 28 | LDO | Decentralised finance | 10.1 | 23.0 | 1.09 | 0.21 | 0.00 (-0.02) | 0.21 | 1.51 | 10.7 | 21.4 | 42.8 | 85.7 | Kraken Futures | 962 |  | portfolio25 |
| 29 | BTC | Payments / store of value | 0.6 | 15.9 | 1.04 | 0.21 | 0.05 (+0.05) | 0.26 | 1.50 | 0.4* | 0.9* | 1.7* | 3.5 | Kraken Futures | 962 |  | portfolio25 |
| 30 | SOL | Smart-contract platforms | 3.3 | 23.8 | 1.10 | 0.20 | 0.00 (+0.00) | 0.20 | 1.50 | 3.3 | 6.6 | 13.2 | 26.3 | Kraken Futures | 962 |  | final7 |
| 31 | APT | venue: Layer 1 | 8.6 | 25.2 | 1.11 | 0.19 | 0.00 (-0.07) | 0.19 | 1.49 | 54.6 | 109.2 | 218.5 | 437.0 | Kraken Futures | 962 |  |  |
| 32 | DOT | Smart-contract platforms | 5.8 | 27.1 | 1.12 | 0.18 | 0.00 (-0.06) | 0.18 | 1.48 | 35.9 | 71.9 | 143.7 | 287.5 | Kraken Futures | 962 |  | portfolio25 |
| 33 | COMP | venue: DeFi | 21.5 | 12.1 | 0.92 | 0.38 | 0.00 (-0.23) | 0.38 | 1.47 | 1.6* | 3.1 | 6.3 | 12.6 | Kraken Futures | 962 |  |  |
| 34 | CRV | Decentralised finance | 15.7 | 30.0 | 1.02 | 0.28 | 0.00 (-0.01) | 0.28 | 1.47 | 13.6 | 27.3 | 54.6 | 109.1 | Kraken Futures | 962 |  | portfolio25 |
| 35 | LTC | Payments / store of value | 5.8 | 20.0 | 1.04 | 0.26 | 0.00 (-0.01) | 0.26 | 1.46 | 4.9 | 9.7 | 19.5 | 39.0 | Kraken Futures | 962 |  | portfolio25 |
| 36 | OP | venue: Layer 2 | 11.0 | 25.8 | 1.09 | 0.21 | 0.00 (-0.05) | 0.21 | 1.45 | 25.9 | 51.8 | 103.5 | 207.1 | Kraken Futures | 962 |  |  |
| 37 | ETH | Smart-contract platforms | 0.7 | 20.6 | 1.10 | 0.16 | 0.04 (+0.04) | 0.20 | 1.45 | 1.1* | 2.2* | 4.4 | 8.8 | Kraken Futures | 962 |  | portfolio25 |
| 38 | SAND | venue: Gaming | 21.3 | 19.1 | 1.01 | 0.29 | 0.00 (-0.24) | 0.29 | 1.44 | 55.2 | 110.4 | 220.8 | 441.6 | Kraken Futures | 962 |  |  |
| 39 | DYDX | venue: DeFi | 17.2 | 27.6 | 1.00 | 0.25 | 0.05 (+0.05) | 0.30 | 1.43 | 29.0 | 58.0 | 116.0 | 232.0 | Kraken Futures | 962 |  |  |
| 40 | TRB | venue: DeFi | 26.7 | 5.9 | 0.92 | 0.38 | 0.00 (-0.34) | 0.38 | 1.43 | 13.1 | 26.3 | 52.5 | 105.0 | Binance | 899 |  |  |
| 41 | ALGO | Smart-contract platforms | 20.6 | 23.6 | 0.95 | 0.35 | 0.00 (-0.08) | 0.35 | 1.42 | 12.9 | 25.9 | 51.7 | 103.4 | Kraken Futures | 962 |  | portfolio25 |
| 42 | C98 | venue: DeFi | 43.0 | 6.5 | 0.82 | 0.48 | 0.00 (-0.22) | 0.48 | 1.42 | 202.6 | 405.3 | 810.6 | 1621.1 | Binance | 928 |  |  |
| 43 | DOGE | Meme | 2.1 | 23.3 | 1.12 | 0.17 | 0.02 (+0.02) | 0.18 | 1.41 | 28.3 | 56.5 | 113.1 | 226.1 | Kraken Futures | 962 |  | portfolio25 |
| 44 | AVAX | Smart-contract platforms | 6.2 | 23.6 | 1.09 | 0.21 | 0.00 (-0.03) | 0.21 | 1.41 | 24.0 | 48.0 | 96.1 | 192.1 | Kraken Futures | 962 |  | portfolio25 |
| 45 | QTUM | venue: DeFi | 19.5 | 5.0 | 0.89 | 0.41 | 0.00 (-0.29) | 0.41 | 1.40 | 2.3* | 4.7 | 9.3 | 18.6 | Kraken Futures | 962 |  |  |
| 46 | LINK | Data / infrastructure | 4.7 | 22.8 | 1.08 | 0.21 | 0.01 (+0.01) | 0.22 | 1.40 | 1.7* | 3.5 | 6.9 | 13.8 | Kraken Futures | 962 |  | final7 |
| 47 | CAKE | venue: DeFi | 22.0 | 4.0 | 0.83 | 0.47 | 0.00 (-0.23) | 0.47 | 1.39 | 1.0* | 1.9* | 3.8 | 7.7 | Binance | 748 |  |  |
| 48 | SHIB | Meme | 6.1 | 19.1 | 1.08 | 0.22 | 0.00 (-0.06) | 0.22 | 1.39 | 378.0 | 756.0 | 1512.1 | 3024.2 | Binance | 962 |  | final7 |
| 49 | TLM | venue: Gaming | 81.7 | 16.2 | 0.70 | 0.60 | 0.00 (-0.15) | 0.60 | 1.38 | 165.1 | 330.2 | 660.4 | 1320.8 | Binance | 915 |  |  |
| 50 | JASMY | venue: Web3 | 25.3 | 22.9 | 0.92 | 0.38 | 0.00 (-0.10) | 0.38 | 1.38 | 429.3 | 858.5 | 1717.0 | 3434.0 | Kraken Futures | 962 |  |  |
| 51 | FLOW | venue: Layer 1 | 57.6 | 13.4 | 0.72 | 0.58 | 0.00 (-0.37) | 0.58 | 1.37 | 95.0 | 189.9 | 379.8 | 759.6 | Kraken Futures | 962 |  |  |
| 52 | GALA | venue: Gaming | 16.5 | 25.2 | 1.03 | 0.27 | 0.00 (-0.07) | 0.27 | 1.37 | 938.2 | 1876.3 | 3752.6 | 7505.2 | Kraken Futures | 962 |  |  |
| 53 | XTZ | venue: Layer 1 | 30.6 | 16.9 | 0.80 | 0.50 | 0.00 (-0.15) | 0.50 | 1.36 | 5.7 | 11.4 | 22.8 | 45.5 | Kraken Futures | 962 |  |  |
| 54 | ETC | venue: Layer 1 | 12.8 | 15.2 | 0.98 | 0.32 | 0.00 (-0.11) | 0.32 | 1.35 | 2.3* | 4.7 | 9.4 | 18.7 | Kraken Futures | 962 |  |  |
| 55 | STX | venue: DeFi | 33.0 | 18.3 | 0.87 | 0.43 | 0.00 (-0.11) | 0.43 | 1.35 | 5.1 | 10.2 | 20.3 | 40.7 | Kraken Futures | 962 |  |  |
| 56 | MANA | Applications | 16.7 | 16.4 | 0.95 | 0.35 | 0.00 (-0.16) | 0.35 | 1.34 | 20.9 | 41.8 | 83.7 | 167.3 | Kraken Futures | 962 |  |  |
| 57 | ATOM | Smart-contract platforms | 24.1 | 21.8 | 0.83 | 0.47 | 0.00 (-0.18) | 0.47 | 1.34 | 10.0 | 19.9 | 39.9 | 79.7 | Kraken Futures | 962 |  | portfolio25 |
| 58 | IOTX | venue: DePIN | 28.9 | 4.4 | 0.69 | 0.45 | 0.16 (+0.16) | 0.61 | 1.33 | 53.5 | 107.1 | 214.1 | 428.3 | Binance | 717 |  |  |
| 59 | CHZ | venue: Community | 38.1 | 21.6 | 0.79 | 0.51 | 0.00 (-0.15) | 0.51 | 1.32 | 142.4 | 284.8 | 569.5 | 1139.1 | Kraken Futures | 962 |  |  |
| 60 | LPT | venue: Community | 58.0 | 13.6 | 0.47 | 0.83 | 0.00 (-0.43) | 0.83 | 1.32 | 10.9 | 21.8 | 43.7 | 87.4 | Kraken Futures | 962 |  |  |
| 61 | EGLD | venue: Layer 1 | 35.5 | 13.4 | 0.79 | 0.51 | 0.00 (-0.08) | 0.51 | 1.31 | 53.1 | 106.2 | 212.4 | 424.9 | Kraken Futures | 962 |  |  |
| 62 | SUPER | venue: DeFi | 42.5 | 6.4 | 0.71 | 0.59 | 0.00 (-0.49) | 0.59 | 1.30 | 9.5 | 19.1 | 38.2 | 76.3 | Binance | 956 |  |  |
| 63 | SUSHI | venue: DeFi | 36.4 | 19.0 | 0.80 | 0.50 | 0.00 (-0.08) | 0.50 | 1.30 | 7.7 | 15.3 | 30.6 | 61.2 | Kraken Futures | 962 |  |  |
| 64 | RUNE | venue: DeFi | 47.4 | 15.2 | 0.60 | 0.70 | 0.00 (-0.03) | 0.70 | 1.29 | 2.1* | 4.2 | 8.4 | 16.7 | Kraken Futures | 962 |  |  |
| 65 | ENS | venue: DeFi | 28.3 | 13.2 | 0.85 | 0.45 | 0.00 (-0.02) | 0.45 | 1.28 | 3.2 | 6.4 | 12.9 | 25.8 | Kraken Futures | 962 |  |  |
| 66 | SNX | venue: DeFi | 52.7 | 16.4 | 0.61 | 0.69 | 0.00 (-0.15) | 0.69 | 1.28 | 7.9 | 15.8 | 31.6 | 63.1 | Kraken Futures | 962 |  |  |
| 67 | RSR | venue: DeFi | 23.4 | 8.6 | 0.69 | 0.36 | 0.25 (+0.25) | 0.61 | 1.27 | 898.5 | 1797.1 | 3594.1 | 7188.2 | Binance | 803 |  |  |
| 68 | GRT | Data / infrastructure | 37.3 | 15.3 | 0.77 | 0.53 | 0.00 (-0.19) | 0.53 | 1.26 | 59.0 | 118.1 | 236.1 | 472.3 | Kraken Futures | 962 |  | portfolio25 |
| 69 | IMX | venue: Layer 2 | 44.7 | 13.7 | 0.70 | 0.60 | 0.00 (-0.02) | 0.60 | 1.26 | 11.6 | 23.2 | 46.5 | 93.0 | Kraken Futures | 962 |  |  |
| 70 | YFI | venue: DeFi | 63.9 | 5.5 | 0.46 | 0.84 | 0.00 (-0.38) | 0.84 | 1.25 | 6.0 | 12.0 | 24.0 | 48.1 | Kraken Futures | 962 |  |  |
| 71 | APE | venue: Community | 81.2 | 25.6 | 0.47 | 0.83 | 0.00 (-0.10) | 0.83 | 1.24 | 22.8 | 45.5 | 91.1 | 182.1 | Kraken Futures | 962 |  |  |
| 72 | CVX | venue: DeFi | 68.8 | 10.9 | 0.26 | 0.74 | 0.30 (+0.30) | 1.04 | 1.23 | 1.0* | 2.0* | 4.0 | 7.9 | Kraken Futures | 962 |  |  |
| 73 | EUR | venue: Forex | 25.3 | 0.2 | -5.53 | 4.72 | 2.11 (+2.11) | 6.83 | 1.12 | 0.8* | 1.5* | 3.0 | 6.0 | Binance | 598 |  |  |


---

# SECOND RUN (all 81 coins that passed the filters, risk flags not applied): SUPERSEDED

Superseded on 2026-12-07 by the operator's decision above (8 coins excluded, PAXG kept). Kept as it was; its tables are in `f4_coin_ranking/second_run/tables.md`.

## F4 coin ranking (2026-12-07): the inputs of topic 69 measured on every Kraken perpetual, and the ranking they give (second run; the first is kept below, superseded)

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

**Second run (the designer session, the operator's go, 2026-12-07):** after the first run showed the spread estimate was
wrong for liquid coins, rerun with (1) spread and slippage from the order book: 12 rounds of the 81 ranked coins, 75 seconds
apart (about 15 minutes, 17:00 to 17:13 UTC), medians; the Corwin-Schultz estimate dropped from the ranking, kept as a column "not used"; (2)
funding counted only as a cost: funding_c = max(0, yearly funding x 0.627); the signed value kept as a column; everything else
unchanged (T, fee, S, σ, correlations, units). The new ranking is the main one; the first is kept below.

## Method (changes from the first run only; the rest is in the first run's method below)
- Order book: 12 rounds, all 81 ranked coins fetched concurrently, 75 s apart; first 60 levels of each side kept
  (`books_rerun.jsonl.gz`). Typical spread = median over the 12 of (ask - bid) / mid. Slippage at 25 and 250 USD =
  median over the 12 of the cost of buying and of selling that amount, beyond half the spread.
- Funding cost = max(0, yearly funding x 0.627 net long share) ÷ σ; a coin whose funding pays the portfolio's side gets 0, not a gain.
- Limit: the 12 rounds cover 15 minutes of one afternoon (17:00 to 17:13 UTC, Monday): they say nothing of other hours.

## Expected outcomes (written before the second run)
| # | Outcome | What it would mean |
|---|---|---|
| Y1 | Large liquid coins (BTC, ETH, SOL, XRP) move up, as their book spread is 1 bp or less | the first ranking's low place for them came from the estimated spread |
| Y2 | Coins first by negative funding (AXS, DEXE, CTSI, MOVR) lose their lead | funding as income was moving the top |
| Y3 | The score still peaks early and falls slowly | the cut stays soft |
| Y4 | 25 and 250 USD slippage still give nearly the same ranking | order size does not matter at these accounts |

## During the run
- 12 rounds, 0 errors, 81 coins each. Order-book spread median 19.5 bp over the 81 (largest 81.7 bp).
- The Corwin-Schultz estimate and the book median disagree by more than a factor 2 on **58 of 81** coins, while their medians are almost equal (ratio 0.98): the estimate is noise around the right level, not a bias; it is no use per coin.

## Reading
(2026-12-07, evening Paris; files in `f4_coin_ranking/`: `inputs.csv` (all 195 coins), `ranking_slip250.csv` (main), `ranking_slip25.csv`, `analysis.json`, `books_rerun.jsonl.gz`; `first_run/` holds the first run's files)

**Said first: what is weak.**
- The 12 snapshots cover 15 minutes of one afternoon: a calm window; the spread at night or in a fall is not measured.
- Slippage is 0 for 70 of 81 coins at 250 USD (nonzero for 11, largest 12.9 bp) and 0 for 80 at 25 USD (one coin, 6.7 bp): at these sizes it hardly enters.
- T = 187 is from daily snapshots of unrounded positions (probably too high for the live bot); funding is one backward-looking year; 64 of 81 coins have funding that pays the portfolio's side and so cost 0; only 17 pay a funding cost.
- Counts per filter, inputs T, net long share and fee: unchanged from the first run (below).

**Outcome:**
| # | Result |
|---|---|
| Y1 | partly: BTC, ETH, SOL, XRP, DOGE rank **35, 42, 33, 23, 49** of 81 (first run: 75, 76, 74, 69, 77). Now in the middle (23 to 49), not last: with the same S, a calmer coin carries the same cost as a larger loss in Sharpe, and they are the most correlated |
| Y2 | confirmed: the first run's top (CTSI, SUPER, LPT, AXS) are gone or lower (CTSI now 18); the top 30 shares only 17 coins with the first run's (rank correlation 0.34) |
| Y3 | confirmed: the score **peaks at rank 7 (1.96)**; 1.84 at rank 4, 1.94 at rank 8, 1.79 at rank 15 (-9 %), 1.57 at rank 30, 1.43 at rank 50, 0.89 at rank 81. The cut is nearer than before but still not sharp |
| Y4 | confirmed: same top 30, rank correlation 1.000, same peak. Order size does not matter here |

**Units below 3 (first rank at which the coin has under 3 units per normal position):** 6 at 250 USD, 22 at 500, 35 at 1,000, 35 at 2,000. At the peak (7 coins) 2 coins are under 3 units at 250 USD and none at the other accounts.

**Where the top is now:** 1 ZEC (privacy flag), 2 DEXE, 3 SYN, 4 QNT, 5 MOVR, 6 PAXG (tokenised gold, flagged), 7 DASH (privacy, flagged). Three of the first seven carry a risk flag or are not a coin; among the first 30, 5 are flagged (ZEC, PAXG, DASH, XMR, ZEN).

**Step back: what does it show, and what one change would a practitioner make?**
- With a measured spread and funding as a cost only, the ranking is driven by what is left: σ (the unit of cost), correlation, and a few thin coins' spreads. The flagged privacy coins rise (not explained here: their σ and correlations were not looked at one by one). The operator's cut then depends more on the risk flag decision (drop flagged coins, then re-rank) than on the score, which is flat past rank 4.
- One change: rerun the ranking with the flagged coins removed (privacy, stablecoin or gold, exchange token, algorithmic stablecoin ecosystem), as a variant: the operator decides the list first. Then the spread over a full day (snapshots at 6 hours of the day) to see whether 15 minutes of a calm afternoon is representative.

## The tables
Columns: `net` = 1.3 - cost; `trade cost` and `funding cost` are the two parts of cost in Sharpe units per year (the signed funding value in brackets: negative = longs receive; not used); `u250` to `u2000` = units per normal position at that account at the coin's rank (a star: under 3); `CS bp (not used)` = the Corwin-Schultz estimate, for reading; `warm-up d` = days the venue's hourly history allows; `v8` = the coin was in v8's 25 or its 7 final coins.

### MAIN: order-book spread (median of 12), 250 USD order's slippage, funding as a cost only (81 coins; score peaks at rank 7)

| rank | coin | category | spread book bp | CS bp (not used) | net | trade cost | funding cost (signed value) | cost | score | u250 | u500 | u1000 | u2000 | source | warm-up d | risk | v8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZEC | Privacy | 7.2 | 45.5 | 1.18 | 0.12 | 0.00 (-0.01) | 0.12 | 1.18 | 7.9 | 15.8 | 31.6 | 63.2 | Kraken Futures | 962 | privacy | portfolio25 |
| 2 | DEXE | venue: AI | 37.4 | 28.5 | 1.09 | 0.21 | 0.00 (-0.47) | 0.21 | 1.52 | 316.1 | 632.1 | 1264.3 | 2528.5 | Binance | 460 |  |  |
| 3 | SYN | venue: Layer 2 | 25.5 | 36.8 | 1.12 | 0.16 | 0.02 (+0.02) | 0.18 | 1.72 | 303.0 | 606.0 | 1211.9 | 2423.9 | Binance | 837 |  |  |
| 4 | QNT | venue: DeFi | 8.2 | 18.3 | 1.11 | 0.14 | 0.05 (+0.05) | 0.19 | 1.84 | 12.8 | 25.6 | 51.1 | 102.3 | Kraken Futures | 962 |  |  |
| 5 | MOVR | venue: Web3 | 25.6 | 18.0 | 1.12 | 0.18 | 0.00 (-0.15) | 0.18 | 1.90 | 177.9 | 355.7 | 711.5 | 1423.0 | Binance | 936 |  |  |
| 6 | PAXG | venue: Stablecoin | 2.7 | 6.4 | 0.70 | 0.40 | 0.20 (+0.20) | 0.60 | 1.94 | 2.7* | 5.3 | 10.6 | 21.2 | Binance | 962 | stablecoin / tokenised gold (venue category) |  |
| 7 **peak** | DASH | Privacy | 6.7 | 33.5 | 1.17 | 0.13 | 0.00 (-0.03) | 0.13 | 1.96 | 2.9* | 5.7 | 11.4 | 22.9 | Kraken Futures | 962 | privacy | final7 |
| 8 | BCH | Payments / store of value | 6.2 | 21.0 | 1.11 | 0.19 | 0.00 (-0.01) | 0.19 | 1.94 | 4.0 | 8.0 | 16.0 | 32.0 | Kraken Futures | 962 |  | portfolio25 |
| 9 | ALICE | venue: Gaming | 36.4 | 9.5 | 0.96 | 0.34 | 0.00 (-0.28) | 0.34 | 1.92 | 82.2 | 164.5 | 329.0 | 657.9 | Kraken Futures | 962 |  |  |
| 10 | XMR | Privacy | 14.6 | 31.8 | 0.90 | 0.26 | 0.13 (+0.13) | 0.40 | 1.90 | 1.9* | 3.8 | 7.6 | 15.3 | Kraken Futures | 962 | privacy | portfolio25 |
| 11 | XLM | Payments / store of value | 10.7 | 24.6 | 1.06 | 0.24 | 0.00 (-0.02) | 0.24 | 1.87 | 44.0 | 88.0 | 176.0 | 352.1 | Kraken Futures | 962 |  | final7 |
| 12 | BICO | venue: Web3 | 66.1 | 19.6 | 0.90 | 0.40 | 0.00 (-0.15) | 0.40 | 1.85 | 650.4 | 1300.8 | 2601.5 | 5203.1 | Binance | 950 |  |  |
| 13 | FIL | Data / infrastructure | 7.4 | 28.2 | 1.12 | 0.18 | 0.00 (-0.06) | 0.18 | 1.83 | 111.9 | 223.8 | 447.6 | 895.2 | Kraken Futures | 962 |  | portfolio25 |
| 14 | RAY | venue: DeFi | 11.4 | 17.2 | 1.10 | 0.20 | 0.00 (-0.21) | 0.20 | 1.81 | 3.6 | 7.1 | 14.3 | 28.5 | Binance | 774 |  |  |
| 15 | TRX | Smart-contract platforms | 5.7 | 5.6 | 0.76 | 0.54 | 0.00 (-0.24) | 0.54 | 1.79 | 15.0 | 29.9 | 59.8 | 119.7 | Kraken Futures | 962 |  | portfolio25 |
| 16 | UNI | Decentralised finance | 5.1 | 31.5 | 1.15 | 0.15 | 0.00 (-0.01) | 0.15 | 1.77 | 9.5 | 18.9 | 37.9 | 75.8 | Kraken Futures | 962 |  | final7 |
| 17 | ICP | venue: Layer 1 | 12.4 | 27.5 | 1.07 | 0.23 | 0.00 (-0.09) | 0.23 | 1.75 | 21.6 | 43.3 | 86.5 | 173.0 | Kraken Futures | 962 |  |  |
| 18 | CTSI | venue: DeFi | 48.6 | 9.6 | 0.83 | 0.47 | 0.00 (-0.49) | 0.47 | 1.73 | 199.9 | 399.9 | 799.8 | 1599.6 | Binance | 922 |  |  |
| 19 | AAVE | Decentralised finance | 5.9 | 27.4 | 1.13 | 0.17 | 0.00 (-0.02) | 0.17 | 1.71 | 3.7 | 7.4 | 14.8 | 29.6 | Kraken Futures | 962 |  | portfolio25 |
| 20 | ZEN | venue: DeFi | 27.1 | 17.2 | 0.93 | 0.37 | 0.00 (-0.04) | 0.37 | 1.70 | 8.9 | 17.8 | 35.7 | 71.3 | Binance | 732 | privacy |  |
| 21 | CFX | venue: Web3 | 26.0 | 7.8 | 0.90 | 0.40 | 0.00 (-0.22) | 0.40 | 1.68 | 104.3 | 208.7 | 417.4 | 834.8 | Binance | 962 |  |  |
| 22 | NEAR | Smart-contract platforms | 9.1 | 39.0 | 1.13 | 0.17 | 0.00 (-0.01) | 0.17 | 1.67 | 1.0* | 2.0* | 3.9 | 7.8 | Kraken Futures | 962 |  | portfolio25 |
| 23 | XRP | Payments / store of value | 2.5 | 22.3 | 1.11 | 0.19 | 0.01 (+0.01) | 0.19 | 1.65 | 3.3 | 6.6 | 13.1 | 26.2 | Kraken Futures | 962 |  | portfolio25 |
| 24 | FET | AI | 9.8 | 32.9 | 1.11 | 0.19 | 0.01 (+0.01) | 0.19 | 1.64 | 26.8 | 53.6 | 107.2 | 214.4 | Kraken Futures | 739 |  | final7 |
| 25 | AXS | venue: Gaming | 27.1 | 24.0 | 1.00 | 0.30 | 0.00 (-0.45) | 0.30 | 1.63 | 45.9 | 91.8 | 183.6 | 367.2 | Kraken Futures | 962 |  |  |
| 26 | HBAR | venue: Layer 1 | 13.1 | 19.5 | 1.00 | 0.30 | 0.00 (-0.01) | 0.30 | 1.61 | 45.9 | 91.8 | 183.7 | 367.3 | Binance | 895 |  |  |
| 27 | ARB | venue: Layer 2 | 8.7 | 29.6 | 1.12 | 0.18 | 0.00 (-0.02) | 0.18 | 1.60 | 21.2 | 42.4 | 84.9 | 169.8 | Kraken Futures | 962 |  |  |
| 28 | BAT | Applications | 29.2 | 12.5 | 0.94 | 0.36 | 0.00 (-0.14) | 0.36 | 1.59 | 34.4 | 68.7 | 137.4 | 274.8 | Kraken Futures | 962 |  |  |
| 29 | ADA | Smart-contract platforms | 5.8 | 27.2 | 1.10 | 0.20 | 0.00 (-0.02) | 0.20 | 1.58 | 15.9 | 31.8 | 63.6 | 127.2 | Kraken Futures | 962 |  | portfolio25 |
| 30 | INJ | Decentralised finance | 8.6 | 33.7 | 1.12 | 0.18 | 0.00 (-0.02) | 0.18 | 1.57 | 3.8 | 7.5 | 15.1 | 30.2 | Kraken Futures | 962 |  | portfolio25 |
| 31 | LDO | Decentralised finance | 10.1 | 23.0 | 1.09 | 0.21 | 0.00 (-0.02) | 0.21 | 1.56 | 9.7 | 19.3 | 38.7 | 77.4 | Kraken Futures | 962 |  | portfolio25 |
| 32 | ROSE | venue: AI | 23.5 | 6.9 | 0.99 | 0.31 | 0.00 (-0.14) | 0.31 | 1.55 | 542.1 | 1084.1 | 2168.2 | 4336.5 | Binance | 772 |  |  |
| 33 | SOL | Smart-contract platforms | 3.3 | 23.8 | 1.10 | 0.20 | 0.00 (+0.00) | 0.20 | 1.54 | 3.0* | 6.0 | 12.0 | 23.9 | Kraken Futures | 962 |  | final7 |
| 34 | APT | venue: Layer 1 | 8.6 | 25.2 | 1.11 | 0.19 | 0.00 (-0.07) | 0.19 | 1.54 | 49.8 | 99.6 | 199.2 | 398.4 | Kraken Futures | 962 |  |  |
| 35 | BTC | Payments / store of value | 0.6 | 15.9 | 1.04 | 0.21 | 0.05 (+0.05) | 0.26 | 1.53 | 0.4* | 0.7* | 1.4* | 2.9* | Kraken Futures | 962 |  | portfolio25 |
| 36 | DOT | Smart-contract platforms | 5.8 | 27.1 | 1.12 | 0.18 | 0.00 (-0.06) | 0.18 | 1.52 | 31.9 | 63.9 | 127.8 | 255.6 | Kraken Futures | 962 |  | portfolio25 |
| 37 | COMP | venue: DeFi | 21.5 | 12.1 | 0.92 | 0.38 | 0.00 (-0.23) | 0.38 | 1.51 | 1.4* | 2.8* | 5.6 | 11.2 | Kraken Futures | 962 |  |  |
| 38 | CRV | Decentralised finance | 15.7 | 30.0 | 1.02 | 0.28 | 0.00 (-0.01) | 0.28 | 1.50 | 12.2 | 24.4 | 48.8 | 97.7 | Kraken Futures | 962 |  | portfolio25 |
| 39 | OP | venue: Layer 2 | 11.0 | 25.8 | 1.09 | 0.21 | 0.00 (-0.05) | 0.21 | 1.50 | 23.9 | 47.8 | 95.6 | 191.1 | Kraken Futures | 962 |  |  |
| 40 | C98 | venue: DeFi | 43.0 | 6.5 | 0.82 | 0.48 | 0.00 (-0.22) | 0.48 | 1.49 | 212.8 | 425.5 | 851.1 | 1702.2 | Binance | 928 |  |  |
| 41 | LTC | Payments / store of value | 5.8 | 20.0 | 1.04 | 0.26 | 0.00 (-0.01) | 0.26 | 1.48 | 4.2 | 8.3 | 16.6 | 33.3 | Kraken Futures | 962 |  | portfolio25 |
| 42 | ETH | Smart-contract platforms | 0.7 | 20.6 | 1.10 | 0.16 | 0.04 (+0.04) | 0.20 | 1.48 | 1.0* | 1.9* | 3.9 | 7.8 | Kraken Futures | 962 |  | portfolio25 |
| 43 | SAND | venue: Gaming | 21.3 | 19.1 | 1.01 | 0.29 | 0.00 (-0.24) | 0.29 | 1.47 | 48.8 | 97.6 | 195.1 | 390.3 | Kraken Futures | 962 |  |  |
| 44 | TRB | venue: DeFi | 26.7 | 5.9 | 0.92 | 0.38 | 0.00 (-0.34) | 0.38 | 1.46 | 11.9 | 23.9 | 47.7 | 95.5 | Binance | 899 |  |  |
| 45 | ALGO | Smart-contract platforms | 20.6 | 23.6 | 0.95 | 0.35 | 0.00 (-0.08) | 0.35 | 1.46 | 11.8 | 23.6 | 47.1 | 94.2 | Kraken Futures | 962 |  | portfolio25 |
| 46 | DYDX | venue: DeFi | 17.2 | 27.6 | 0.99 | 0.27 | 0.05 (+0.05) | 0.31 | 1.45 | 24.6 | 49.2 | 98.3 | 196.7 | Kraken Futures | 962 |  |  |
| 47 | AVAX | Smart-contract platforms | 6.2 | 23.6 | 1.09 | 0.21 | 0.00 (-0.03) | 0.21 | 1.45 | 22.5 | 45.0 | 89.9 | 179.9 | Kraken Futures | 962 |  | portfolio25 |
| 48 | QTUM | venue: DeFi | 19.5 | 5.0 | 0.89 | 0.41 | 0.00 (-0.29) | 0.41 | 1.44 | 2.2* | 4.4 | 8.7 | 17.5 | Kraken Futures | 962 |  |  |
| 49 | DOGE | Meme | 2.1 | 23.3 | 1.12 | 0.17 | 0.02 (+0.02) | 0.18 | 1.44 | 24.8 | 49.6 | 99.2 | 198.4 | Kraken Futures | 962 |  | portfolio25 |
| 50 | BNB | venue: Layer 1 | 7.2 | 13.1 | 0.93 | 0.34 | 0.03 (+0.03) | 0.37 | 1.43 | 0.3* | 0.5* | 1.1* | 2.1* | Binance | 962 | exchange token |  |
| 51 | LINK | Data / infrastructure | 4.7 | 22.8 | 1.08 | 0.21 | 0.01 (+0.01) | 0.22 | 1.43 | 1.6* | 3.1 | 6.2 | 12.5 | Kraken Futures | 962 |  | final7 |
| 52 | CAKE | venue: DeFi | 22.0 | 4.0 | 0.83 | 0.47 | 0.00 (-0.23) | 0.47 | 1.42 | 0.9* | 1.7* | 3.5 | 6.9 | Binance | 748 |  |  |
| 53 | TLM | venue: Gaming | 81.7 | 16.2 | 0.70 | 0.60 | 0.00 (-0.15) | 0.60 | 1.42 | 152.6 | 305.3 | 610.5 | 1221.1 | Binance | 915 |  |  |
| 54 | SHIB | Meme | 6.1 | 19.1 | 1.06 | 0.24 | 0.00 (-0.06) | 0.24 | 1.41 | 336.0 | 672.0 | 1344.1 | 2688.1 | Binance | 962 |  | final7 |
| 55 | JASMY | venue: Web3 | 25.3 | 22.9 | 0.92 | 0.38 | 0.00 (-0.10) | 0.38 | 1.41 | 390.2 | 780.5 | 1560.9 | 3121.8 | Kraken Futures | 962 |  |  |
| 56 | FLOW | venue: Layer 1 | 57.6 | 13.4 | 0.72 | 0.58 | 0.00 (-0.37) | 0.58 | 1.40 | 86.5 | 172.9 | 345.9 | 691.8 | Kraken Futures | 962 |  |  |
| 57 | GALA | venue: Gaming | 16.5 | 25.2 | 1.00 | 0.30 | 0.00 (-0.07) | 0.30 | 1.39 | 855.9 | 1711.7 | 3423.4 | 6846.9 | Kraken Futures | 962 |  |  |
| 58 | XTZ | venue: Layer 1 | 30.6 | 16.9 | 0.80 | 0.50 | 0.00 (-0.15) | 0.50 | 1.39 | 5.2 | 10.4 | 20.8 | 41.6 | Kraken Futures | 962 |  |  |
| 59 | ETC | venue: Layer 1 | 12.8 | 15.2 | 0.98 | 0.32 | 0.00 (-0.11) | 0.32 | 1.38 | 2.1* | 4.3 | 8.6 | 17.1 | Kraken Futures | 962 |  |  |
| 60 | STX | venue: DeFi | 33.0 | 18.3 | 0.87 | 0.43 | 0.00 (-0.11) | 0.43 | 1.37 | 4.7 | 9.3 | 18.7 | 37.3 | Kraken Futures | 962 |  |  |
| 61 | ATOM | Smart-contract platforms | 24.1 | 21.8 | 0.83 | 0.47 | 0.00 (-0.18) | 0.47 | 1.37 | 9.3 | 18.6 | 37.2 | 74.5 | Kraken Futures | 962 |  | portfolio25 |
| 62 | MANA | Applications | 16.7 | 16.4 | 0.92 | 0.38 | 0.00 (-0.16) | 0.38 | 1.36 | 18.9 | 37.8 | 75.6 | 151.1 | Kraken Futures | 962 |  |  |
| 63 | IOTX | venue: DePIN | 28.9 | 4.4 | 0.69 | 0.45 | 0.16 (+0.16) | 0.61 | 1.35 | 49.3 | 98.6 | 197.1 | 394.3 | Binance | 717 |  |  |
| 64 | CHZ | venue: Community | 38.1 | 21.6 | 0.79 | 0.51 | 0.00 (-0.15) | 0.51 | 1.35 | 131.3 | 262.5 | 525.0 | 1050.1 | Kraken Futures | 962 |  |  |
| 65 | LUNA2 | venue: Layer 1 | 62.6 | 4.1 | 0.56 | 0.74 | 0.00 (-0.07) | 0.74 | 1.34 | 346.3 | 692.5 | 1385.1 | 2770.2 | Kraken Futures | 962 | algorithmic stablecoin ecosystem |  |
| 66 | LPT | venue: Community | 58.0 | 13.6 | 0.47 | 0.83 | 0.00 (-0.43) | 0.83 | 1.33 | 9.9 | 19.9 | 39.7 | 79.4 | Kraken Futures | 962 |  |  |
| 67 | EGLD | venue: Layer 1 | 35.5 | 13.4 | 0.79 | 0.51 | 0.00 (-0.08) | 0.51 | 1.33 | 48.4 | 96.7 | 193.4 | 386.8 | Kraken Futures | 962 |  |  |
| 68 | SUPER | venue: DeFi | 42.5 | 6.4 | 0.71 | 0.59 | 0.00 (-0.49) | 0.59 | 1.32 | 8.7 | 17.4 | 34.8 | 69.6 | Binance | 956 |  |  |
| 69 | SUSHI | venue: DeFi | 36.4 | 19.0 | 0.80 | 0.50 | 0.00 (-0.08) | 0.50 | 1.32 | 7.0 | 14.0 | 28.0 | 55.9 | Kraken Futures | 962 |  |  |
| 70 | RUNE | venue: DeFi | 47.4 | 15.2 | 0.60 | 0.70 | 0.00 (-0.03) | 0.70 | 1.31 | 1.9* | 3.8 | 7.7 | 15.3 | Kraken Futures | 962 |  |  |
| 71 | SNX | venue: DeFi | 52.7 | 16.4 | 0.61 | 0.69 | 0.00 (-0.15) | 0.69 | 1.30 | 7.3 | 14.7 | 29.3 | 58.7 | Kraken Futures | 962 |  |  |
| 72 | ENS | venue: DeFi | 28.3 | 13.2 | 0.85 | 0.45 | 0.00 (-0.02) | 0.45 | 1.30 | 2.9* | 5.8 | 11.6 | 23.3 | Kraken Futures | 962 |  |  |
| 73 | RSR | venue: DeFi | 23.4 | 8.6 | 0.69 | 0.36 | 0.25 (+0.25) | 0.61 | 1.29 | 824.7 | 1649.3 | 3298.7 | 6597.4 | Binance | 803 |  |  |
| 74 | GRT | Data / infrastructure | 37.3 | 15.3 | 0.77 | 0.53 | 0.00 (-0.19) | 0.53 | 1.28 | 54.3 | 108.5 | 217.0 | 434.0 | Kraken Futures | 962 |  | portfolio25 |
| 75 | IMX | venue: Layer 2 | 44.7 | 13.7 | 0.70 | 0.60 | 0.00 (-0.02) | 0.60 | 1.28 | 10.7 | 21.4 | 42.8 | 85.5 | Kraken Futures | 962 |  |  |
| 76 | YFI | venue: DeFi | 63.9 | 5.5 | 0.46 | 0.84 | 0.00 (-0.38) | 0.84 | 1.27 | 5.5 | 11.1 | 22.1 | 44.3 | Kraken Futures | 962 |  |  |
| 77 | APE | venue: Community | 81.2 | 25.6 | 0.37 | 0.93 | 0.00 (-0.10) | 0.93 | 1.26 | 21.0 | 42.0 | 84.0 | 167.9 | Kraken Futures | 962 |  |  |
| 78 | CVX | venue: DeFi | 68.8 | 10.9 | 0.26 | 0.74 | 0.30 (+0.30) | 1.04 | 1.25 | 0.9* | 1.8* | 3.7 | 7.3 | Kraken Futures | 962 |  |  |
| 79 | USDT | venue: Stablecoin | 1.0 | 0.2 | -5.57 | 6.87 | 0.00 (-3.66) | 6.87 | 1.15 | 0.8* | 1.5* | 3.0 | 6.0 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |
| 80 | EUR | venue: Forex | 25.3 | 0.2 | -5.53 | 4.72 | 2.11 (+2.11) | 6.83 | 1.05 | 0.7* | 1.4* | 2.7* | 5.5 | Binance | 598 |  |  |
| 81 | USDC | venue: Stablecoin | 5.0 | 0.1 | -9.39 | 10.69 | 0.00 (-3.20) | 10.69 | 0.89 | 0.7* | 1.5* | 2.9* | 5.9 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |

### Same with the 25 USD order's slippage (81 coins; score peaks at rank 7)

| rank | coin | category | spread book bp | CS bp (not used) | net | trade cost | funding cost (signed value) | cost | score | u250 | u500 | u1000 | u2000 | source | warm-up d | risk | v8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZEC | Privacy | 7.2 | 45.5 | 1.18 | 0.12 | 0.00 (-0.01) | 0.12 | 1.18 | 7.9 | 15.8 | 31.6 | 63.2 | Kraken Futures | 962 | privacy | portfolio25 |
| 2 | DEXE | venue: AI | 37.4 | 28.5 | 1.09 | 0.21 | 0.00 (-0.47) | 0.21 | 1.52 | 316.1 | 632.1 | 1264.3 | 2528.5 | Binance | 460 |  |  |
| 3 | SYN | venue: Layer 2 | 25.5 | 36.8 | 1.12 | 0.16 | 0.02 (+0.02) | 0.18 | 1.72 | 303.0 | 606.0 | 1211.9 | 2423.9 | Binance | 837 |  |  |
| 4 | QNT | venue: DeFi | 8.2 | 18.3 | 1.12 | 0.13 | 0.05 (+0.05) | 0.18 | 1.84 | 12.8 | 25.6 | 51.1 | 102.3 | Kraken Futures | 962 |  |  |
| 5 | MOVR | venue: Web3 | 25.6 | 18.0 | 1.12 | 0.18 | 0.00 (-0.15) | 0.18 | 1.90 | 177.9 | 355.7 | 711.5 | 1423.0 | Binance | 936 |  |  |
| 6 | PAXG | venue: Stablecoin | 2.7 | 6.4 | 0.70 | 0.40 | 0.20 (+0.20) | 0.60 | 1.95 | 2.7* | 5.3 | 10.6 | 21.2 | Binance | 962 | stablecoin / tokenised gold (venue category) |  |
| 7 **peak** | DASH | Privacy | 6.7 | 33.5 | 1.17 | 0.13 | 0.00 (-0.03) | 0.13 | 1.96 | 2.9* | 5.7 | 11.4 | 22.9 | Kraken Futures | 962 | privacy | final7 |
| 8 | BCH | Payments / store of value | 6.2 | 21.0 | 1.11 | 0.19 | 0.00 (-0.01) | 0.19 | 1.94 | 4.0 | 8.0 | 16.0 | 32.0 | Kraken Futures | 962 |  | portfolio25 |
| 9 | ALICE | venue: Gaming | 36.4 | 9.5 | 0.96 | 0.34 | 0.00 (-0.28) | 0.34 | 1.92 | 82.2 | 164.5 | 329.0 | 657.9 | Kraken Futures | 962 |  |  |
| 10 | XMR | Privacy | 14.6 | 31.8 | 0.91 | 0.26 | 0.13 (+0.13) | 0.39 | 1.90 | 1.9* | 3.8 | 7.6 | 15.3 | Kraken Futures | 962 | privacy | portfolio25 |
| 11 | XLM | Payments / store of value | 10.7 | 24.6 | 1.06 | 0.24 | 0.00 (-0.02) | 0.24 | 1.88 | 44.0 | 88.0 | 176.0 | 352.1 | Kraken Futures | 962 |  | final7 |
| 12 | BICO | venue: Web3 | 66.1 | 19.6 | 0.90 | 0.40 | 0.00 (-0.15) | 0.40 | 1.85 | 650.4 | 1300.8 | 2601.5 | 5203.1 | Binance | 950 |  |  |
| 13 | FIL | Data / infrastructure | 7.4 | 28.2 | 1.12 | 0.18 | 0.00 (-0.06) | 0.18 | 1.83 | 111.9 | 223.8 | 447.6 | 895.2 | Kraken Futures | 962 |  | portfolio25 |
| 14 | RAY | venue: DeFi | 11.4 | 17.2 | 1.10 | 0.20 | 0.00 (-0.21) | 0.20 | 1.81 | 3.6 | 7.1 | 14.3 | 28.5 | Binance | 774 |  |  |
| 15 | TRX | Smart-contract platforms | 5.7 | 5.6 | 0.76 | 0.54 | 0.00 (-0.24) | 0.54 | 1.79 | 15.0 | 29.9 | 59.8 | 119.7 | Kraken Futures | 962 |  | portfolio25 |
| 16 | UNI | Decentralised finance | 5.1 | 31.5 | 1.15 | 0.15 | 0.00 (-0.01) | 0.15 | 1.77 | 9.5 | 18.9 | 37.9 | 75.8 | Kraken Futures | 962 |  | final7 |
| 17 | ICP | venue: Layer 1 | 12.4 | 27.5 | 1.07 | 0.23 | 0.00 (-0.09) | 0.23 | 1.75 | 21.6 | 43.3 | 86.5 | 173.0 | Kraken Futures | 962 |  |  |
| 18 | CTSI | venue: DeFi | 48.6 | 9.6 | 0.83 | 0.47 | 0.00 (-0.49) | 0.47 | 1.73 | 199.9 | 399.9 | 799.8 | 1599.6 | Binance | 922 |  |  |
| 19 | AAVE | Decentralised finance | 5.9 | 27.4 | 1.13 | 0.17 | 0.00 (-0.02) | 0.17 | 1.71 | 3.7 | 7.4 | 14.8 | 29.6 | Kraken Futures | 962 |  | portfolio25 |
| 20 | ZEN | venue: DeFi | 27.1 | 17.2 | 0.93 | 0.37 | 0.00 (-0.04) | 0.37 | 1.70 | 8.9 | 17.8 | 35.7 | 71.3 | Binance | 732 | privacy |  |
| 21 | CFX | venue: Web3 | 26.0 | 7.8 | 0.90 | 0.40 | 0.00 (-0.22) | 0.40 | 1.68 | 104.3 | 208.7 | 417.4 | 834.8 | Binance | 962 |  |  |
| 22 | NEAR | Smart-contract platforms | 9.1 | 39.0 | 1.13 | 0.17 | 0.00 (-0.01) | 0.17 | 1.67 | 1.0* | 2.0* | 3.9 | 7.8 | Kraken Futures | 962 |  | portfolio25 |
| 23 | XRP | Payments / store of value | 2.5 | 22.3 | 1.11 | 0.18 | 0.01 (+0.01) | 0.19 | 1.65 | 3.3 | 6.6 | 13.1 | 26.2 | Kraken Futures | 962 |  | portfolio25 |
| 24 | FET | AI | 9.8 | 32.9 | 1.11 | 0.19 | 0.01 (+0.01) | 0.19 | 1.64 | 26.8 | 53.6 | 107.2 | 214.4 | Kraken Futures | 739 |  | final7 |
| 25 | AXS | venue: Gaming | 27.1 | 24.0 | 1.00 | 0.30 | 0.00 (-0.45) | 0.30 | 1.63 | 45.9 | 91.8 | 183.6 | 367.2 | Kraken Futures | 962 |  |  |
| 26 | HBAR | venue: Layer 1 | 13.1 | 19.5 | 1.00 | 0.30 | 0.00 (-0.01) | 0.30 | 1.61 | 45.9 | 91.8 | 183.7 | 367.3 | Binance | 895 |  |  |
| 27 | ARB | venue: Layer 2 | 8.7 | 29.6 | 1.12 | 0.18 | 0.00 (-0.02) | 0.18 | 1.60 | 21.2 | 42.4 | 84.9 | 169.8 | Kraken Futures | 962 |  |  |
| 28 | BAT | Applications | 29.2 | 12.5 | 0.95 | 0.35 | 0.00 (-0.14) | 0.35 | 1.59 | 34.4 | 68.7 | 137.4 | 274.8 | Kraken Futures | 962 |  |  |
| 29 | ADA | Smart-contract platforms | 5.8 | 27.2 | 1.10 | 0.20 | 0.00 (-0.02) | 0.20 | 1.58 | 15.9 | 31.8 | 63.6 | 127.2 | Kraken Futures | 962 |  | portfolio25 |
| 30 | INJ | Decentralised finance | 8.6 | 33.7 | 1.12 | 0.18 | 0.00 (-0.02) | 0.18 | 1.57 | 3.8 | 7.5 | 15.1 | 30.2 | Kraken Futures | 962 |  | portfolio25 |
| 31 | LDO | Decentralised finance | 10.1 | 23.0 | 1.09 | 0.21 | 0.00 (-0.02) | 0.21 | 1.56 | 9.7 | 19.3 | 38.7 | 77.4 | Kraken Futures | 962 |  | portfolio25 |
| 32 | ROSE | venue: AI | 23.5 | 6.9 | 0.99 | 0.31 | 0.00 (-0.14) | 0.31 | 1.55 | 542.1 | 1084.1 | 2168.2 | 4336.5 | Binance | 772 |  |  |
| 33 | SOL | Smart-contract platforms | 3.3 | 23.8 | 1.10 | 0.20 | 0.00 (+0.00) | 0.20 | 1.55 | 3.0* | 6.0 | 12.0 | 23.9 | Kraken Futures | 962 |  | final7 |
| 34 | APT | venue: Layer 1 | 8.6 | 25.2 | 1.11 | 0.19 | 0.00 (-0.07) | 0.19 | 1.54 | 49.8 | 99.6 | 199.2 | 398.4 | Kraken Futures | 962 |  |  |
| 35 | BTC | Payments / store of value | 0.6 | 15.9 | 1.04 | 0.21 | 0.05 (+0.05) | 0.26 | 1.53 | 0.4* | 0.7* | 1.4* | 2.9* | Kraken Futures | 962 |  | portfolio25 |
| 36 | DOT | Smart-contract platforms | 5.8 | 27.1 | 1.12 | 0.18 | 0.00 (-0.06) | 0.18 | 1.52 | 31.9 | 63.9 | 127.8 | 255.6 | Kraken Futures | 962 |  | portfolio25 |
| 37 | COMP | venue: DeFi | 21.5 | 12.1 | 0.92 | 0.38 | 0.00 (-0.23) | 0.38 | 1.51 | 1.4* | 2.8* | 5.6 | 11.2 | Kraken Futures | 962 |  |  |
| 38 | CRV | Decentralised finance | 15.7 | 30.0 | 1.02 | 0.28 | 0.00 (-0.01) | 0.28 | 1.50 | 12.2 | 24.4 | 48.8 | 97.7 | Kraken Futures | 962 |  | portfolio25 |
| 39 | OP | venue: Layer 2 | 11.0 | 25.8 | 1.09 | 0.21 | 0.00 (-0.05) | 0.21 | 1.50 | 23.9 | 47.8 | 95.6 | 191.1 | Kraken Futures | 962 |  |  |
| 40 | C98 | venue: DeFi | 43.0 | 6.5 | 0.82 | 0.48 | 0.00 (-0.22) | 0.48 | 1.49 | 212.8 | 425.5 | 851.1 | 1702.2 | Binance | 928 |  |  |
| 41 | LTC | Payments / store of value | 5.8 | 20.0 | 1.04 | 0.26 | 0.00 (-0.01) | 0.26 | 1.48 | 4.2 | 8.3 | 16.6 | 33.3 | Kraken Futures | 962 |  | portfolio25 |
| 42 | ETH | Smart-contract platforms | 0.7 | 20.6 | 1.10 | 0.16 | 0.04 (+0.04) | 0.20 | 1.48 | 1.0* | 1.9* | 3.9 | 7.8 | Kraken Futures | 962 |  | portfolio25 |
| 43 | SAND | venue: Gaming | 21.3 | 19.1 | 1.01 | 0.29 | 0.00 (-0.24) | 0.29 | 1.47 | 48.8 | 97.6 | 195.1 | 390.3 | Kraken Futures | 962 |  |  |
| 44 | DYDX | venue: DeFi | 17.2 | 27.6 | 1.00 | 0.25 | 0.05 (+0.05) | 0.30 | 1.46 | 25.7 | 51.4 | 102.8 | 205.6 | Kraken Futures | 962 |  |  |
| 45 | ALGO | Smart-contract platforms | 20.6 | 23.6 | 0.95 | 0.35 | 0.00 (-0.08) | 0.35 | 1.46 | 11.8 | 23.6 | 47.1 | 94.2 | Kraken Futures | 962 |  | portfolio25 |
| 46 | TRB | venue: DeFi | 26.7 | 5.9 | 0.92 | 0.38 | 0.00 (-0.34) | 0.38 | 1.45 | 11.4 | 22.8 | 45.7 | 91.3 | Binance | 899 |  |  |
| 47 | AVAX | Smart-contract platforms | 6.2 | 23.6 | 1.09 | 0.21 | 0.00 (-0.03) | 0.21 | 1.45 | 22.5 | 45.0 | 89.9 | 179.9 | Kraken Futures | 962 |  | portfolio25 |
| 48 | QTUM | venue: DeFi | 19.5 | 5.0 | 0.89 | 0.41 | 0.00 (-0.29) | 0.41 | 1.44 | 2.2* | 4.4 | 8.7 | 17.5 | Kraken Futures | 962 |  |  |
| 49 | DOGE | Meme | 2.1 | 23.3 | 1.12 | 0.17 | 0.02 (+0.02) | 0.18 | 1.44 | 24.8 | 49.6 | 99.2 | 198.4 | Kraken Futures | 962 |  | portfolio25 |
| 50 | BNB | venue: Layer 1 | 7.2 | 13.1 | 0.93 | 0.34 | 0.03 (+0.03) | 0.37 | 1.43 | 0.3* | 0.5* | 1.1* | 2.1* | Binance | 962 | exchange token |  |
| 51 | LINK | Data / infrastructure | 4.7 | 22.8 | 1.08 | 0.21 | 0.01 (+0.01) | 0.22 | 1.43 | 1.6* | 3.1 | 6.2 | 12.5 | Kraken Futures | 962 |  | final7 |
| 52 | CAKE | venue: DeFi | 22.0 | 4.0 | 0.83 | 0.47 | 0.00 (-0.23) | 0.47 | 1.42 | 0.9* | 1.7* | 3.5 | 6.9 | Binance | 748 |  |  |
| 53 | TLM | venue: Gaming | 81.7 | 16.2 | 0.70 | 0.60 | 0.00 (-0.15) | 0.60 | 1.42 | 152.6 | 305.3 | 610.5 | 1221.1 | Binance | 915 |  |  |
| 54 | SHIB | Meme | 6.1 | 19.1 | 1.08 | 0.22 | 0.00 (-0.06) | 0.22 | 1.41 | 336.0 | 672.0 | 1344.1 | 2688.1 | Binance | 962 |  | final7 |
| 55 | JASMY | venue: Web3 | 25.3 | 22.9 | 0.92 | 0.38 | 0.00 (-0.10) | 0.38 | 1.41 | 390.2 | 780.5 | 1560.9 | 3121.8 | Kraken Futures | 962 |  |  |
| 56 | FLOW | venue: Layer 1 | 57.6 | 13.4 | 0.72 | 0.58 | 0.00 (-0.37) | 0.58 | 1.40 | 86.5 | 172.9 | 345.9 | 691.8 | Kraken Futures | 962 |  |  |
| 57 | GALA | venue: Gaming | 16.5 | 25.2 | 1.03 | 0.27 | 0.00 (-0.07) | 0.27 | 1.39 | 855.9 | 1711.7 | 3423.4 | 6846.9 | Kraken Futures | 962 |  |  |
| 58 | XTZ | venue: Layer 1 | 30.6 | 16.9 | 0.80 | 0.50 | 0.00 (-0.15) | 0.50 | 1.39 | 5.2 | 10.4 | 20.8 | 41.6 | Kraken Futures | 962 |  |  |
| 59 | ETC | venue: Layer 1 | 12.8 | 15.2 | 0.98 | 0.32 | 0.00 (-0.11) | 0.32 | 1.38 | 2.1* | 4.3 | 8.6 | 17.1 | Kraken Futures | 962 |  |  |
| 60 | STX | venue: DeFi | 33.0 | 18.3 | 0.87 | 0.43 | 0.00 (-0.11) | 0.43 | 1.38 | 4.7 | 9.3 | 18.7 | 37.3 | Kraken Futures | 962 |  |  |
| 61 | MANA | Applications | 16.7 | 16.4 | 0.95 | 0.35 | 0.00 (-0.16) | 0.35 | 1.37 | 19.2 | 38.4 | 76.8 | 153.6 | Kraken Futures | 962 |  |  |
| 62 | ATOM | Smart-contract platforms | 24.1 | 21.8 | 0.83 | 0.47 | 0.00 (-0.18) | 0.47 | 1.36 | 9.2 | 18.3 | 36.6 | 73.3 | Kraken Futures | 962 |  | portfolio25 |
| 63 | IOTX | venue: DePIN | 28.9 | 4.4 | 0.69 | 0.45 | 0.16 (+0.16) | 0.61 | 1.36 | 49.3 | 98.6 | 197.1 | 394.3 | Binance | 717 |  |  |
| 64 | CHZ | venue: Community | 38.1 | 21.6 | 0.79 | 0.51 | 0.00 (-0.15) | 0.51 | 1.35 | 131.3 | 262.5 | 525.0 | 1050.1 | Kraken Futures | 962 |  |  |
| 65 | LUNA2 | venue: Layer 1 | 62.6 | 4.1 | 0.56 | 0.74 | 0.00 (-0.07) | 0.74 | 1.34 | 346.3 | 692.5 | 1385.1 | 2770.2 | Kraken Futures | 962 | algorithmic stablecoin ecosystem |  |
| 66 | LPT | venue: Community | 58.0 | 13.6 | 0.47 | 0.83 | 0.00 (-0.43) | 0.83 | 1.34 | 9.9 | 19.9 | 39.7 | 79.4 | Kraken Futures | 962 |  |  |
| 67 | EGLD | venue: Layer 1 | 35.5 | 13.4 | 0.79 | 0.51 | 0.00 (-0.08) | 0.51 | 1.33 | 48.4 | 96.7 | 193.4 | 386.8 | Kraken Futures | 962 |  |  |
| 68 | SUPER | venue: DeFi | 42.5 | 6.4 | 0.71 | 0.59 | 0.00 (-0.49) | 0.59 | 1.32 | 8.7 | 17.4 | 34.8 | 69.6 | Binance | 956 |  |  |
| 69 | SUSHI | venue: DeFi | 36.4 | 19.0 | 0.80 | 0.50 | 0.00 (-0.08) | 0.50 | 1.32 | 7.0 | 14.0 | 28.0 | 55.9 | Kraken Futures | 962 |  |  |
| 70 | RUNE | venue: DeFi | 47.4 | 15.2 | 0.60 | 0.70 | 0.00 (-0.03) | 0.70 | 1.31 | 1.9* | 3.8 | 7.7 | 15.3 | Kraken Futures | 962 |  |  |
| 71 | SNX | venue: DeFi | 52.7 | 16.4 | 0.61 | 0.69 | 0.00 (-0.15) | 0.69 | 1.30 | 7.3 | 14.7 | 29.3 | 58.7 | Kraken Futures | 962 |  |  |
| 72 | ENS | venue: DeFi | 28.3 | 13.2 | 0.85 | 0.45 | 0.00 (-0.02) | 0.45 | 1.30 | 2.9* | 5.8 | 11.6 | 23.3 | Kraken Futures | 962 |  |  |
| 73 | RSR | venue: DeFi | 23.4 | 8.6 | 0.69 | 0.36 | 0.25 (+0.25) | 0.61 | 1.29 | 824.7 | 1649.3 | 3298.7 | 6597.4 | Binance | 803 |  |  |
| 74 | GRT | Data / infrastructure | 37.3 | 15.3 | 0.77 | 0.53 | 0.00 (-0.19) | 0.53 | 1.28 | 54.3 | 108.5 | 217.0 | 434.0 | Kraken Futures | 962 |  | portfolio25 |
| 75 | IMX | venue: Layer 2 | 44.7 | 13.7 | 0.70 | 0.60 | 0.00 (-0.02) | 0.60 | 1.28 | 10.7 | 21.4 | 42.8 | 85.5 | Kraken Futures | 962 |  |  |
| 76 | YFI | venue: DeFi | 63.9 | 5.5 | 0.46 | 0.84 | 0.00 (-0.38) | 0.84 | 1.27 | 5.5 | 11.1 | 22.1 | 44.3 | Kraken Futures | 962 |  |  |
| 77 | APE | venue: Community | 81.2 | 25.6 | 0.47 | 0.83 | 0.00 (-0.10) | 0.83 | 1.26 | 21.0 | 42.0 | 84.0 | 167.9 | Kraken Futures | 962 |  |  |
| 78 | CVX | venue: DeFi | 68.8 | 10.9 | 0.26 | 0.74 | 0.30 (+0.30) | 1.04 | 1.25 | 0.9* | 1.8* | 3.7 | 7.3 | Kraken Futures | 962 |  |  |
| 79 | USDT | venue: Stablecoin | 1.0 | 0.2 | -5.57 | 6.87 | 0.00 (-3.66) | 6.87 | 1.15 | 0.8* | 1.5* | 3.0 | 6.0 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |
| 80 | EUR | venue: Forex | 25.3 | 0.2 | -5.53 | 4.72 | 2.11 (+2.11) | 6.83 | 1.05 | 0.7* | 1.4* | 2.7* | 5.5 | Binance | 598 |  |  |
| 81 | USDC | venue: Stablecoin | 5.0 | 0.1 | -9.39 | 10.69 | 0.00 (-3.20) | 10.69 | 0.89 | 0.7* | 1.5* | 2.9* | 5.9 | Kraken Futures | 962 | stablecoin / tokenised gold (venue category) |  |


---

## FIRST RUN (estimated spread, funding as income): SUPERSEDED

Superseded on 2026-12-07 by the run above, because the Corwin-Schultz spread (hourly bars) disagreed with the order book by more than a factor 2 on 54 of 81 coins (BTC 15.9 bp against 1.3 bp), and funding counted as income put coins first only because shorts had paid them over the year. Kept as it was for the record; its tables are in `f4_coin_ranking/first_run/tables.md`.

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

