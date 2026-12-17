# Night of 2026-12-17, session 2: coin selection (branch `night20261217-coin-selection`)

## The need (re-read at the start of every iteration)
**"Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose."**

**This session's own need:** a rule that says which coins the live bot trades, with a clear business reason, standard
(one rule for every coin, an explicit mechanism), clean, and that beats the present choice (the 24 tested coins, live
since 2026-12-09 with v8) on years not used to choose, after the costs of trading live. The operator: "our coin
selection mechanism has been designed quickly"; on the ranking (topic 71): "either the ranking is wrongly designed, or
by pure luck the profit is bad, or something else, but either we remove it, we enhance it, or we use it".
The business question (topic 69): which coins should the live bot trade, chosen by a rule rather than by hand, so that
the portfolio earns the most for its risk after the costs of trading live?

## Expected outcomes (from the night's plan, before any measure)
(a) a rule beats the present choice on windows 19-32 chosen on 1-18 (or by a rolling review), most windows, luck at or
under 5 %, the return at a 20 % fall above, with a business reason; (b) no rule does: the list of what was tried, why
each failed, and the aspect not yet measured. Never "nothing can be done".

## What is read (common/data_use.md; said for every measure)
- **Coins read (30):** the portfolio group's coins with a step 9 common record and a measured cost: AAVE ADA ALGO ATOM
  AVAX BCH BTC CRV DOGE DOT ETH FIL GRT INJ LDO LTC NEAR TRX XRP (the 19 live coins that are not final coins); ZEC and
  XMR (out of live by the operator's risk filter: data only, never chosen); the 9 coins of the coin-choice replay ALICE
  APT ARB AXS BAT CFX ICP PAXG QNT (their coin-days, `runs/coin_choice_replay/coin_days_tool_records.csv.gz`).
- **Never read:** the final group XLM, SOL, DASH, UNI, LINK, FET, SHIB (5 of them are live coins: the present choice
  is measured here on its 19 other coins). Not read for lack of a measured cost or a record: ONDO, PEPE, SUI, TAO, MANA.
- **Years:** the 32 research windows (2016-01 to 2026-08), each coin from its first usable window. "Chosen on" and
  "judged on" are given for every test.
- **The portfolio:** v8's 15 books at their rule-5 weights, unchanged (rule R4: held strategies never change); each
  coin's day = the books' weighted returns with the engine's costs added back, minus the coin's measured cost (fee +
  half the book spread + slippage at 25 USD, the order books of 2026-12-07) on the traded share; coins averaged day by
  day (rule 6) at their coin factors. Unrounded (no account): rounding is a reading at an account, not a choice of coins.

## Files
`runs/night_20261217/coin_selection/`: `build_coin_days.py` (the data, `coin_days.csv.gz`), then one script and one
output per iteration (named below). Every script says why it cannot leak.

Check of the data: per coin, the Sharpe before costs reproduces the coin-choice replay's (BTC 2.08, ADA 1.95 against
1.97, ALICE −0.31, QNT 0.15, APT 0.01, PAXG 0.78, NEAR 1.71 against 1.70).

## Iterations
(written before and after each measure; times in UTC)

### Iteration 1 (00:15): does a coin's result for the portfolio persist? (`iter1_persistence.py`)
**Step back.** The word not yet measured is "chosen by a rule ... earns the most": topic 69 forbade choosing by past
profit (it fits the history), topic 71 saw new coins earn less. Before any rule on characteristics, the first question
is whether a coin's own past result says anything about its future one. If not, no choice by past result can work, and
only costs, risk and slow characteristics remain.
**Hypothesis and business reason.** A coin's market has a lasting character (how its moves continue, who trades it), so
v8's trend-and-rebound strategies could suit some coins lastingly. Mechanism: rank the coins each 1 January by their
Sharpe after costs on all days before; hold the top half for the year.
**Expected (written before):** (a) weak persistence: year-to-year rank correlation between 0 and 0.2, not above luck
(p > 0.05), the halves' correlation near 0; the top-half rule within the random lists (luck > 10 %). (b) If
persistence is real (rho >= 0.3, p <= 0.05) and the top half beats random lists, a choice by past result is not only a
fit. Prior: (a), from topic 71 point 4 and the few coins.
**Read:** 30 coins (pool 28 + ZEC, XMR as data in parts 1, 2; the pool only in part 3), 2016-01 to 2026-08; the rule
chooses on the days before each 1 January and is judged on the year after (2019 to 2026-08).

**Numbers** (`iter1_persistence.json`):
| Measure | Value |
|---|---|
| Year-to-year rank correlation of the coins' Sharpe after costs (9 pairs of years, 6 to 28 coins each) | **0.26** (luck p 0.003); per pair: 2017→18 0.94, 18→19 −0.32, 19→20 0.43, 20→21 0.55, 21→22 0.44, 22→23 −0.23, 23→24 −0.01, 24→25 0.07, 25→26 0.45 |
| Halves (windows 1-18 against 19-32; 21 coins with a year in each) | rank correlation 0.42 (p 0.06) |
| Rule "top half by past Sharpe", yearly review, judged 2022-2026-08 | Sharpe **1.27**, at a 20 % fall **26.9 %** a year; all eligible coins 1.19 / 23.3 %; bottom half 0.96 / 16.0 %; random halves median 1.12 / 21.0 %; luck (random lists at or above): Sharpe 15.5 %, at 20 % 18.2 % |
| Same, judged 2019-2026-08 | top half 2.10 / 62.9 %; all 1.84 / 52.0 %; random median 1.67 / 44.3 %; luck 0.4 % / 7.1 % |

**Reading.** Neither expected outcome exactly. Persistence exists on average (0.26, beyond luck), but it is carried by
a few coins that stay strong every year: **BTC and ETH** (Sharpe after costs above 0.3 in every year since 2018 except
ETH 2016; ETH 2.13 in 2025, 2.07 in 2026), and the two excluded privacy coins ZEC, XMR. Most other coins swing from
+2 to −2 from one year to the next. On the judge years the rule "top half by past result" is above all coins (+3.6
points a year at a 20 % fall) but within luck (18 %): a sign, not a proof. Its picks are mostly the old, large coins
(BTC, ETH, ADA, XRP, DOGE, LTC): the past-result ranking may be a proxy for a slower characteristic (size, liquidity,
how much the coin follows the market). Before 2022, the top half is only BTC and ETH of 4 to 7 coins: the 2019-2026
figure mixes in the in-sample years.
**Step back.** A practitioner would not pick coins by past profit (it would also make the list turn over every year);
they would ask which slow, nameable trait the persistent coins share, and test that trait as the rule. BTC and ETH are
the largest, most traded and most market-like coins; the reasoning layer found v8 loses most on "coins moving on their
own" (t −14) and "more volatile" ones (t −9). Next: the coins' slow characteristics, measured before each 1 January,
against what v8 earned on each coin the year after.
