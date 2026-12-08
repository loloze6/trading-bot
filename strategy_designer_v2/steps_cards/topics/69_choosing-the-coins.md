# Topic 69: choosing the coins the live bot trades

Status: decided for the live start (2026-12-08: the tested coins, 24); the ranking's use reopened later (topic 71)  
Where: live preparation, the choice of coins (next steps F4, F11); the sizing it feeds (`../common/sizing.md`, topic
66); the live tool that writes the bot's portfolio file (`trading-bot/live/tools/portfolio_from_research.py`)  
Opened: 2026-12-06, by the operator ("selection of coin for the first live bot"); discussed with the designer on
2026-12-07

## Question
**Which coins should the live bot trade, chosen by a rule rather than by hand, so that the portfolio earns the most for
its risk after the costs of trading live?**

## The words
| Word | Meaning |
|---|---|
| **Coin** | any instrument the venue lists as a perpetual future: crypto today, any asset or category the venue offers |
| **Hard filter** | a condition a coin must meet to be considered at all; it removes coins |
| **Ranking** | the order in which coins are taken, from first to last, among those that pass the hard filters; it removes none |
| **Cut** | where to stop in the ranking: a separate decision, from the account and the score |
| **Stable criterion** | a characteristic that changes slowly (a coin's typical spread, its correlation with the others): it serves to choose coins |
| **Daily criterion** | a characteristic that changes every day (today's spread, today's funding): it could become a strategy's input, never a choice of coins |
| **Spread** | the gap between the best price to sell and the best price to buy, as a share of the price; each trade pays half of it |
| **Slippage** | how far the price moves against an order while it fills, for an order of our size, as a share of the price |
| **Funding** | what a perpetual future's holder pays or receives every few hours to keep its price near the coin's; a cost of holding a position |
| **Turnover** | how many times a year a coin's position is fully traded (the sum of its changes over a year, in units of its average size) |
| **Cost in Sharpe units** | a coin's yearly cost of trading and holding, divided by its yearly volatility: what the cost takes off the coin's Sharpe ratio |
| **Correlation** | how much two coins' daily returns move together, from −1 to 1 |
| **Normal position** | what the bot typically holds on a coin on a day it holds something (`../common/sizing.md`, topic 66) |
| **Kraken unit** | the smallest quantity the venue accepts for the contract |

## The hard filters (they remove coins)
1. **The venue lists it** as a tradeable perpetual (Kraken Futures: 195 on 2026-12-07). Any asset, any category.
2. **Historical data exists somewhere** (the venue's futures, its spot market, or another venue, for the coin itself),
   covering the longest warm-up plus at least a year: so the strategies can be backtested on it before trading (the common
   record, mechanical), its coin factor measured, and live compared with a backtest. A coin need not have been tested
   already: the final test showed v8 holding on 7 coins no step had used (Sharpe 1.48 against holding's 0.37).
3. **The venue's own history covers the warm-up** (v8: 962 days) without a hole; a coin that does not is **labelled**
   with the warm-up it allows (not removed from the table): it could run the strategies with shorter warm-ups.
4. **Not a type at regulatory or structural risk** (privacy coins, exchange tokens, algorithmic stablecoins): a contract
   that becomes untradeable while the bot holds it (delisted, halted, reduce-only) is a risk no backtest shows (e.g.
   LUNA in May 2022, FTT in November 2022; privacy coins delisted by several exchanges under European rules from 2024).
   Flagged for the operator's decision, not scored.

## The ranking (it removes none)
### Assumptions
1. **Every coin has the same expected Sharpe before costs, S.** Coins are never ranked by past profit: that would fit
   the history. The strategies are generic: confirmed on 25 coins, held on 7 unused ones.
2. **Every coin carries the same risk:** the sizing does it (the coin factor, `../common/sizing.md`).
3. **Costs and correlations are measurable and stable** (stable criteria only).

Under them, the portfolio's Sharpe is the coins' average Sharpe after costs divided by a diversification penalty, all
in one unit: no weight to choose.

### Step A: each coin's cost, in Sharpe units per year
```
cost_c = T × (½ spread_c + slippage_c + fee) ÷ σ_c  +  funding_c ÷ σ_c
net_c  = S − cost_c
```
| Term | What | Measured |
|---|---|---|
| T | turnover per year | once, on v8's records: the same strategies trade every coin alike |
| ½ spread_c + slippage_c + fee | the cost of one trade, as a share of the price | per coin: typical spread, slippage at our order size; the venue's fee (the same for all) |
| σ_c | the coin's yearly volatility | per coin. Positions are sized by risk, so the same spread costs less on a coin that moves more: this is where volatility belongs, as the unit of cost, not as a criterion of its own |
| funding_c | the yearly funding paid on the positions held | per coin, from its funding history and the side the portfolio holds |
| S | the expected Sharpe per coin before costs | once: v8 ≈ 2.07 ÷ 1.61 ≈ 1.3 |

### Step B: the order, one coin at a time
```
score(set) = Σ_{c in set} net_c  ÷  √( Σ_i Σ_j ρ_ij )          (ρ_ii = 1)
```
- Start with the coin of the highest net_c.
- Add, at each step, the coin that raises the score most (or lowers it least).
- Go on to the last coin: the order of addition is the **ranking**.
- ρ_ij is the correlation of two coins' daily price returns (available for any coin with data, even never backtested).
- A coin that is costly, or that moves with those already taken, comes late: cost and diversification are traded
  against each other by the formula itself.
- The rank of a coin depends on those before it (that is what diversification means). Each coin's own net_c is given
  beside, for reading.

### Step C: the cut (a separate decision)
Two numbers read along the ranking:
- the **score**, which stops rising when a coin adds less diversification than it costs;
- the **units per normal position at the account**, which fall as coins are added (less money per coin): at least 3
  Kraken units (topic 66: the coin's drift from its backtest under about 12 %).

The cut is where the score peaks, or where the units fall below 3, whichever comes first. Reading the ranking top to
bottom, the category of each coin is shown, so a portfolio spread across categories can be checked or chosen.

## What the discussion decided (2026-12-07)
| Point | Outcome | Why |
|---|---|---|
| "Already tested" | not a filter | the coins so far were drawn at random; it is time to choose them; testing follows the choice |
| Backtest data | a hard filter: data somewhere, the coin itself | to backtest before trading, measure its coin factor, compare live with a backtest |
| History over the warm-up | a filter with a label, not a removal | a coin with a shorter history may run the strategies with shorter warm-ups |
| Stable against daily criteria | stable ones choose coins; daily ones could become strategy inputs | a coin is chosen for months, a daily value changes every day |
| Volatility | not a criterion | the sizing neutralises it; it stays only as the unit of cost |
| Jump and tail risk | not a criterion | events are not predictable; their persistent part (the type of coin) is in the correlation; their effect is next steps F10 (leverage) |
| Leverage limits | not a criterion | they differ (first tier: about 100× on BTC, ETH, SOL; 50× on ADA, DOGE, PEPE, XMR, ZEC; 10× on GRT) but we use 2 to 3×; the liquidation distance is F10 |
| Futures against spot prices | not a criterion | the operator |
| Category | a check when reading the ranking, not a criterion | it measures the same thing as the correlation, less precisely |
| Operational risk | a hard filter by type, not a score | partly predictable by type, not by history |
| The weights of criteria | none: one formula in Sharpe units | the operator: "real justification ... not random weights" |

## To measure (public data)
On every perpetual the venue lists that passes filters 1 and 2: typical spread and slippage at our order size (order
book), average funding (history), daily returns (volatility, correlations), units per normal position (step, price);
once on v8: the turnover T. Then the table and the ranking.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-07 | The hard filters (venue, data somewhere, warm-up labelled, risk type flagged) and the ranking formula (cost in Sharpe units, then greedy diversification), the cut apart | the operator ("I trust you on the formula") | one unit (Sharpe), assumptions stated, no weight chosen by hand | criteria weighted by hand; ranking by past profit (fits the history) |
| 2026-12-08 (later) | **Revised:** the live list is the coins the strategies were tested on, minus the exclusions and FET (24: AAVE, ADA, ALGO, ATOM, AVAX, BCH, BTC, CRV, DOGE, DOT, ETH, FIL, GRT, INJ, LDO, LTC, NEAR, TRX, XRP, XLM, SOL, UNI, LINK, SHIB); the accepted fall stays 40 %; the ranking's use is reopened later (topic 71) | the operator ("A, keep 40%") | per coin from 2022, the 9 new coins earned 0.47 against about 1.1 for tested coins; on the same pipeline from 2022: tested 24 Sharpe 1.46, top 25 1.34 | the top 25 (its new coins); keeping XMR and ZEC (excluded for their risk, whatever their recent results); "already tested: not a filter" of 2026-12-07 is reversed for the live list |
| 2026-12-08 | The live list: the ranking's top 25 (`runs/COIN_CHOICE_REPLAY_RUN.md`), at the next portfolio change (tomorrow's run keeps `v8_20coins_sized`); FET checked first against the live download (its Kraken futures history has a 2024 gap), replaced by the 26th coin if its strategies cannot warm up; the account 100 USD at start, then 250 and 500 | the operator ("Ok for both") | 20 to 25 coins and measured costs carry the result; the choice among liquid coins matters little (from 2022: top 25 1.50, v8's own coins 1.54) | a list chosen by hand; top 12 (Sharpe 1.20) |
| 2026-12-07 | After the first live backtest (branch `f4-live-backtest`, `runs/F4_LIVE_BACKTEST_RUN.md`: list A 100 USD 11 coins Sharpe 1.35, list B 500 USD 12 coins 1.30 after all costs; the final test's 1.48 is the fair reference): make coin choice and its live backtest a standard mechanism, fix the faults it showed (units from the list's own sizing, as a reading not a cut; the longest history source; measured costs instead of the engine's 18.2 bps default; usable windows checked on the bar-size file; the final test as reference), then replay on the top 12, 20 and 25 at 100 and 500 USD | the operator ("yes ... think standard, replay and adjust what's wrong in the mechanisms") | the faults were in the mechanism, not in one coin | dropping ALICE and QNT for their backtest (choice by past profit; neither shown to lose, t > −2) |
| 2026-12-07 | Filter 4 applied: ZEC, DASH, XMR, ZEN (privacy), USDT, USDC (stablecoins), BNB (exchange token), LUNA2 (successor of a collapsed project) excluded; PAXG kept, un-flagged | the operator ("Ok, exclude the 8 and keep PAXG") | delisting or structural risk a backtest never shows; stablecoins barely move | PAXG flagged by the first list as a stablecoin: it is tokenised gold, a different category |

## Status and next
Measured on the venue's 195 perpetuals (`../runs/F4_COIN_RANKING_RUN.md`, branch `f4-coin-ranking`): 81 pass filter 2; the spread from the order book (12 snapshots), funding as a cost only; the ranking rerun without the 8 excluded coins. Then the cut and the account (F11).
