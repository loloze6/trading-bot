# B21: the census of the tested ideas, on the five standard questions (written by `census.py`; read `runs/B21_RUN.md`)

1474 tested ideas (a backtest record and a step 5 verdict), 76 runs. Ideas with a verdict and no config, left out: 35. Verdicts: inconclusive 796, confirmed 572, no effect 51, mismatch 23, not observable 17, rejected 15.
An idea counts once in each value it holds (shares can add up to more than 100 %). Confirmed: step 5 on the idea's own record; paying: confirmed and step 6 "profitable enough" on it; on the common record: confirmed and profitable on the 25 coins, where that record exists. The regime detector's components count as the idea's, except those that compute the regime itself; this moved 709 ideas (information 239, source of return 158, method 663, signal's form 7).

## 1. What information does it use?

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| price | 1454 | 98.6 % | 563 | 146 | 73 |
| volume | 191 | 13.0 % | 70 | 13 | 5 |
| trades and the order book | 0 | 0.0 % | 0 | 0 | 0 |
| derivatives | 0 | 0.0 % | 0 | 0 | 0 |
| on-chain | 0 | 0.0 % | 0 | 0 | 0 |
| sentiment and news | 0 | 0.0 % | 0 | 0 | 0 |
| macro and other markets | 0 | 0.0 % | 0 | 0 | 0 |
| calendar | 158 | 10.7 % | 113 | 10 | 4 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## 2. Why should it earn? (the source of return)

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| trend | 730 | 49.5 % | 256 | 95 | 57 |
| reversal | 607 | 41.2 % | 261 | 38 | 7 |
| carry | 0 | 0.0 % | 0 | 0 | 0 |
| value | 0 | 0.0 % | 0 | 0 | 0 |
| volatility | 0 | 0.0 % | 0 | 0 | 0 |
| seasonality | 158 | 10.7 % | 113 | 10 | 4 |
| flow and liquidity | 4 | 0.3 % | 0 | 0 | 0 |
| relative value between assets | 0 | 0.0 % | 0 | 0 | 0 |
| event | 0 | 0.0 % | 0 | 0 | 0 |
| none named by the config | 172 | 11.7 % | 63 | 15 | 11 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## 3. Compared with what?

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| the asset's own past | 1474 | 100.0 % | 572 | 146 | 74 |
| other assets at the same time | 0 | 0.0 % | 0 | 0 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## 4. Over what horizon? (the holding period: under a day; 1 to 6 days; 7 to 29 days; 30 days and more)

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| within a day | 123 | 8.3 % | 75 | 4 | 1 |
| days | 1069 | 72.5 % | 427 | 116 | 53 |
| weeks | 267 | 18.1 % | 70 | 26 | 20 |
| months | 15 | 1.0 % | 0 | 0 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## 5. By what method?

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| one rule | 493 | 33.4 % | 171 | 45 | 26 |
| several rules combined | 958 | 65.0 % | 394 | 101 | 47 |
| a statistical model | 23 | 1.6 % | 7 | 0 | 1 |
| a learned model | 0 | 0.0 % | 0 | 0 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## 1, exclusive: the combination of information

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| price | 1143 | 77.5 % | 398 | 125 | 65 |
| price + volume | 153 | 10.4 % | 52 | 11 | 4 |
| price + calendar | 140 | 9.5 % | 104 | 8 | 4 |
| volume | 20 | 1.4 % | 9 | 0 | 1 |
| price + volume + calendar | 18 | 1.2 % | 9 | 2 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## 2, exclusive: the combination of sources of return

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| trend | 635 | 43.1 % | 205 | 85 | 53 |
| reversal | 461 | 31.3 % | 179 | 34 | 5 |
| none named by the config | 172 | 11.7 % | 63 | 15 | 11 |
| reversal + seasonality | 101 | 6.9 % | 69 | 2 | 1 |
| trend + seasonality | 50 | 3.4 % | 38 | 8 | 3 |
| trend + reversal | 44 | 3.0 % | 12 | 2 | 1 |
| seasonality | 6 | 0.4 % | 5 | 0 | 0 |
| flow and liquidity | 4 | 0.3 % | 0 | 0 | 0 |
| trend + reversal + seasonality | 1 | 0.1 % | 1 | 0 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## The signal's form (a sub-level, counted apart; never a source of return)

A way to build the signal. An idea with none of these reads a plain move, level or state.

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| breakout | 57 | 3.9 % | 19 | 11 | 1 |
| failed breakout | 22 | 1.5 % | 2 | 0 | 0 |
| support and resistance | 14 | 0.9 % | 5 | 0 | 0 |
| divergence | 3 | 0.2 % | 0 | 0 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## The grid: information (rows) by source of return (columns), ideas in each cell

| | trend | reversal | carry | value | volatility | seasonality | flow and liquidity | relative value between assets | event | none named by the config |
|---|---|---|---|---|---|---|---|---|---|---|
| price | 730 | 607 | · | · | · | 158 | 4 | · | · | 152 |
| volume | 47 | 73 | · | · | · | 18 | 4 | · | · | 71 |
| trades and the order book | · | · | · | · | · | · | · | · | · | · |
| derivatives | · | · | · | · | · | · | · | · | · | · |
| on-chain | · | · | · | · | · | · | · | · | · | · |
| sentiment and news | · | · | · | · | · | · | · | · | · | · |
| macro and other markets | · | · | · | · | · | · | · | · | · | · |
| calendar | 51 | 102 | · | · | · | 158 | · | · | · | · |

(· an empty cell. An idea reading price and volume, betting on a trend, counts in two cells.)

## By night: the share of ideas

| | Ideas | price only | volume | calendar | trend | reversal | seasonality | flow and liquidity | none named by the config | within a day | days | weeks | months |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| night 3 | 144 | 99 % | 0 % | 1 % | 69 % | 26 % | 1 % | 0 % | 16 % | 0 % | 64 % | 35 % | 1 % |
| night 4 | 136 | 57 % | 32 % | 15 % | 49 % | 56 % | 15 % | 0 % | 4 % | 14 % | 68 % | 18 % | 0 % |
| night 6 | 128 | 77 % | 10 % | 13 % | 47 % | 38 % | 13 % | 0 % | 16 % | 0 % | 62 % | 27 % | 10 % |
| night 7 | 174 | 95 % | 5 % | 1 % | 44 % | 45 % | 1 % | 0 % | 11 % | 0 % | 75 % | 25 % | 0 % |
| night 8 | 177 | 83 % | 17 % | 0 % | 55 % | 29 % | 0 % | 0 % | 18 % | 0 % | 83 % | 17 % | 0 % |
| night 9 | 184 | 96 % | 4 % | 0 % | 69 % | 23 % | 0 % | 0 % | 9 % | 0 % | 71 % | 29 % | 0 % |
| night 10 | 39 | 74 % | 26 % | 0 % | 51 % | 28 % | 0 % | 10 % | 13 % | 0 % | 90 % | 10 % | 0 % |
| night 11 | 38 | 95 % | 5 % | 0 % | 45 % | 37 % | 0 % | 0 % | 26 % | 0 % | 95 % | 5 % | 0 % |
| other runs | 454 | 59 % | 17 % | 26 % | 37 % | 55 % | 26 % | 0 % | 9 % | 23 % | 72 % | 6 % | 0 % |

## What is absent (no idea, or under 2 % of ideas), and whether the bot could express it today

| Question | Value | Ideas | Could the bot express it today? |
|---|---|---|---|
| 1. What information does it use? | trades and the order book | 0 | a component exists for large trades' imbalance (needs the whale feed, a fetcher exists); none for the order book. Data in the backtest's history: I do not know (the Kraken recorder records live data, not the past years) |
| 1. What information does it use? | derivatives | 0 | two funding components exist; the funding fetcher reads Binance futures. Whether the research backtest loads funding for its coins and years: I do not know. Open interest, basis: no component |
| 1. What information does it use? | on-chain | 0 | no component, no on-chain data in the repository |
| 1. What information does it use? | sentiment and news | 0 | two Fear and Greed components exist and a fetcher (one index for the whole market, not per coin); whether the backtest loads it: I do not know. News: no component, no data |
| 1. What information does it use? | macro and other markets | 0 | no component; other coins' bars are in the data, but an idea reads its own coin only (idea_definition.md); no macro data |
| 2. Why should it earn? | carry | 0 | funding components exist (see derivatives); data: I do not know |
| 2. Why should it earn? | value | 0 | no component, no fundamental data (on-chain or other) |
| 2. Why should it earn? | volatility | 0 | no: the bot holds the coin, long or short; it cannot hold a position in volatility itself (options) |
| 2. Why should it earn? | flow and liquidity | 4 | volume-pressure components exist (volume on up against down bars); trades and order book: see above |
| 2. Why should it earn? | relative value between assets | 0 | no component; other coins' bars are in the data; ruled out today by the idea's definition (one coin) and one coin per strategy |
| 2. Why should it earn? | event | 0 | no component, no event data (listings, unlocks, upgrades) |
| 3. Compared with what? | other assets at the same time | 0 | as relative value between assets |
| 4. Over what horizon? | months | 15 | yes: the holding period is set in bars (`min_holding_bars`); a daily idea held 30 days or more |
| 5. By what method? | a statistical model | 23 | yes: three components fit a correlation with later returns (`components.csv`, method) |
| 5. By what method? | a learned model | 0 | no component fits a learned model (the statistical ones fit correlations only) |
