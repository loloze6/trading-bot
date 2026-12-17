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

### Iteration 2 (00:20): do slow characteristics, measured before a date, predict what v8 earns on a coin after? (`iter2_traits.py`)
**Step back.** Iteration 1: a coin's past result persists weakly, carried by BTC and ETH. The words not yet explained:
"which coins" (by what trait) and "for its risk". A rule on a nameable trait is standard and has a business reason; a
rule on past profit is not.
**Hypotheses and business reasons (written before):**
- *follow* (how closely the coin moves with the market) **positive**: v8's strategies read one coin's own trend and
  rebound; a coin moving with the market has trends carried by the whole market's flows (more persistent); a coin moving
  on its own has more idiosyncratic jumps (news, unlocks, listings) that trends cannot foresee. The reasoning layer: v8
  loses most on "coins moving on their own" (t −14, explore half).
- *vol* **negative** (the reasoning layer: "more volatile", t −9): wilder coins gap past the signals.
- *volume*, *age* **positive** (deeper, older markets: fewer jumps, cheaper trading); *costS* **negative** (topic 69).
- *autocorr* positive (trend strategies need moves that continue).
**Expected:** (a) follow's mean information coefficient (IC) above 0.1 with t above 2 on both parts (before 2022 and
from 2022), the strongest trait; vol negative; costS negative but small (costs are small in Sharpe units). (b) no trait
above |t| 2 on both parts: characteristics do not predict; then the coins are, for v8, alike, and the choice is about
costs and diversification only.
**Read:** the pool's 28 coins (cross-section), the market from the 30 readable coins; dates every window start (4
months) and every 1 January, 2018 to 2026-08; each trait on the 365 days before the date; outcome after it.

**Numbers** (`iter2_traits.json`; the panels `iter2_panel_*.csv`). Mean rank correlation (IC) of each trait with v8's
earnings on the coin in the 4 months after (t over the dates in brackets); 12 dates before 2022 (4 to 12 coins), 14
from 2022 (12 to 28 coins):
| Trait | Before 2022 (the choice part) | From 2022 (the judge part) | Expected |
|---|---|---|---|
| **follow** (correlation with the market) | **+0.33 (t 2.8)** | **+0.15 (t 2.1)** | + : held |
| idio (1 − follow²) | −0.33 (−2.8) | −0.15 (−2.1) | the same fact |
| vol | −0.20 (−0.8) | −0.09 (−1.5) | − : the sign, not the strength |
| volume (log median traded value) | +0.03 (0.2) | **+0.21 (t 4.3)** | + : only on the judge part |
| age | −0.06 (−0.3) | +0.11 (1.3) | + : no |
| autocorr | +0.07 (0.3) | −0.06 (−0.9) | + : no |
| costS (cost in Sharpe units) | −0.13 (−1.1) | −0.07 (−1.1) | − small: held, small |
| past (v8's past Sharpe on the coin) | +0.27 (1.6) | +0.10 (2.2) | (iteration 1) |
| beta | −0.02 | −0.03 | none |
Yearly dates (8): the same signs, fewer dates (follow +0.14 from 2022, t 1.6; volume +0.34, t 3.9).
Traits between themselves (ranks, from 2022): follow is nearly independent of vol (−0.06), volume (0.17), age (0.15),
costS (0.03); past is mostly volume (0.75) and costS (−0.49); volume and costS −0.56 (traded coins are cheaper).

**Reading.** Outcome (a) for **follow**: the one trait that predicts on both parts, with the sign the reasoning layer
found on the explore half ("coins moving on their own", t −14) and a business reason. Notably it is **not beta**: what
matters is how much of a coin's move is the market's (its correlation), not how much it amplifies it. **Volume** predicts
strongly but only from 2022: it was found on the judge part, so it cannot be claimed as unseen; it is noted, to be
checked on later years (or explained: before 2022 only 4 to 12 coins, mostly old and traded). Costs, in Sharpe units,
are small and only weakly negative, as topic 71 suspected (the ranking was in practice a diversification ranking).
**Step back.** A practitioner, choosing on the explore half only, would take follow. Next: a rule on follow, chosen
with what was known before 2022 (the trait from the explore half and the reasoning layer), judged on 2022-2026-08,
against the present choice and random lists.

### Iteration 3 (00:25): a rule on "follows the market", chosen before 2022, judged 2022-2026-08 (`iter3_follow_rule.py`)
**Hypothesis and business reason.** v8's strategies read a coin's own trend and rebound; when a coin's moves are mostly
the market's, its trends come from the whole market's flows and continue; when they are its own (news, unlocks,
listings), they jump past the signals. So trade the coins that move with the market. Mechanism (standard, like an index
review): at every window start (every 4 months), each coin's correlation of daily returns with the market (the mean of
the readable coins) over the 365 days before; keep the most correlated half of the eligible coins. Chosen with what
was known before 2022 (iteration 2's explore-half IC +0.33; the reasoning layer's explore half).
**Expected (before):** (a) the rule beats the present choice and the random lists on 2022-2026-08 at a 20 % fall, luck
at or under 5 %, in most windows; the band (keep ⅔, ½, ⅓) all above. (b) above the present choice but within luck
(5 to 20 %): a sign, the fewer coins costing diversification. (c) below: the IC does not survive the loss of
diversification. Prior: (b), because 14 windows of 12 to 28 coins give little power and halving the list raises the
portfolio's swings.
**Read:** pool 28 (and the tested 19 alone), traits on the 365 days before each review, judged on the 4 months after,
2022-01 to 2026-08.

**Numbers** (`iter3_follow_rule.json`; judged 2022-01 to 2026-08; Sharpe / yearly return at a 20 % fall; luck = share
of 500 random lists of the rule's size, from the same eligible coins, at or above the rule):
| Rule (review, pool, share kept) | Rule | Present choice (tested coins) | All eligible | Random, median | Luck (Sharpe / at 20 %) | Windows above the present choice |
|---|---|---|---|---|---|---|
| follow, window, pool 28, ⅔ | 1.23 / 25.7 % | **1.34 / 28.1 %** | 1.12 / 21.3 % | 1.09 / 20.0 % | 8.0 % / 9.4 % | 9 of 14 |
| **follow, window, pool 28, ½ (primary)** | 1.24 / **30.0 %** | 1.34 / 28.1 % | 1.12 / 21.3 % | 1.06 / 18.8 % | 12.0 % / **4.2 %** | 9 of 14 |
| follow, window, pool 28, ⅓ | 1.16 / 20.8 % | 1.34 / 28.1 % | 1.12 / 21.3 % | 1.00 / 16.7 % | 18.6 % / 26.0 % | 6 of 14 |
| follow, window, tested 19, ⅔ | 1.35 / 32.8 % | 1.34 / 28.1 % | | 1.31 / 26.4 % | 31 % / 8.8 % | 9 of 14 |
| follow, window, tested 19, ½ | 1.30 / 27.9 % | 1.34 / 28.1 % | | 1.28 / 25.6 % | 45 % / 36 % | 9 of 14 |
| follow, window, tested 19, ⅓ | 1.02 / 13.5 % | 1.34 / 28.1 % | | 1.20 / 22.5 % | 83 % / 95 % | 6 of 14 |
| follow, year, pool 28, ⅔ / ½ / ⅓ | 1.19 / 26.2 %; 1.16 / 25.8 %; 1.05 / 23.9 % | 1.39 / 29.8 % | 1.19 / 23.3 % | 1.15 to 1.05 | 19 % to 50 % | 9, 10, 6 of 14 |
| follow, year, tested 19, ⅔ / ½ / ⅓ | 1.28 / 28.5 %; 1.30 / 29.2 %; 1.01 / 16.6 % | 1.39 / 29.8 % | | 1.34 to 1.22 | 47 % to 86 % | 9, 9, 6 of 14 |

**Reading.** Outcome (c), mostly. A list cut by "follows the market" beats random lists of its size (the trait is
real), but **not the present choice**: the Sharpe is lower on every row (1.16 to 1.35 against 1.34 to 1.39); only one
row's return at a 20 % fall is higher (tested 19, keep ⅔: 32.8 % against 28.1 %, luck 8.8 %), and not across the
band. The information (IC about 0.15) is smaller than what halving the list costs in diversification. And **the present
choice beats every list drawn from the pool of 28**: the 19 tested coins (1.34) are above all 28 (1.12): the 9 replay
coins pull the portfolio down, as topic 71 saw.
**Step back.** Removing coins costs diversification, so a selection rule must earn more than it costs; with an IC of
0.15 it does not. The present choice is itself a rule in disguise ("coins with a long history": old, traded,
market-like coins). Two questions are still unmeasured: (1) why the ranking picked the coins it did, in its own terms
(topic 71's (a), (b), (c)), with the finding that v8 earns less on coins moving on their own: the ranking's
diversification term rewards exactly those; (2) how many coins, and whether an **entry** rule for new coins (rather
than a cut of the held ones) would add diversification without adding the weak coins.
