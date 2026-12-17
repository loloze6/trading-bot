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
(written before and after each measure; the times are the commits' times, UTC: `git log`)

### Iteration 1: does a coin's result for the portfolio persist? (`iter1_persistence.py`)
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

### Iteration 2: do slow characteristics, measured before a date, predict what v8 earns on a coin after? (`iter2_traits.py`)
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

### Iteration 3: a rule on "follows the market", chosen before 2022, judged 2022-2026-08 (`iter3_follow_rule.py`)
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

### Iteration 4: why the ranking chose coins v8 earns less on, in its own terms (`iter4_ranking_why.py`)
**Step back.** Iteration 3: a cut by "follows the market" does not beat the present choice, but the trait is real. The
operator's question on the ranking (topic 71) is still open in its three parts: (a) price correlations against the
portfolio's returns, (b) "every coin earns the same" false for some kind of coin, (c) the cost term too small.
**Hypothesis (before):** the ranking's diversification term rewards low price correlation, which is exactly "moving on
its own", the trait on which v8 earns less: the ranking's greedy order is pulled toward the coins its assumption 1
overrates. And price diversification overstates the portfolio's: v8's returns on two coins are less correlated than
their prices (v8 is often flat or on opposite sides), so the diversification term buys less than it pays.
**Expected:** (a) v8's return correlations about half the price correlations or less, weakly tied to them (slope under
0.5); (b) v8's Sharpe before costs rises with follow (rank correlation above 0.3), the ranking's rank falls with follow
(top ranks = low follow); (c) the cost term's spread across coins (in Sharpe units) well under the spread of v8's
Sharpe across coins. Or not: say which.
**Read:** pool 28, from 2022; the replay's ranking (its pool coins).

**Numbers** (`iter4_ranking_why.json`; pool 28, from 2022):
| Part | Measure | Value |
|---|---|---|
| (a) price against v8 diversification | 378 pairs: mean price correlation / mean correlation of v8's returns | **0.55 / 0.27**; tied (Pearson 0.85, slope 0.67) |
| (b) the ranking's order | rank correlation of the ranking's rank with the coin's correlation with the market | **+0.68** (top ranks = coins moving on their own: PAXG 0.15, TRX 0.44, QNT 0.61, CFX 0.63, ALICE 0.67; last: ETH 0.87, LTC 0.81, BTC 0.83, AVAX 0.86, ALGO 0.84) |
| (b) assumption 1 | v8's Sharpe before costs: tested coins 1.06 (19), new coins 0.46 (9); rank correlation with follow across the 28 coins +0.27 (p 0.16), within each group about 0 | |
| (c) the cost term | spread (sd) across coins of the cost in Sharpe units 0.13 (range 0.17 to 0.60); of v8's Sharpe before costs 0.49; v8's measured cost drag: mean 0.23, sd 0.12 | |

**Reading.** All three of topic 71's "wrongly designed" parts hold, each in part:
1. **(b) is the main fault.** The ranking's diversification term rewards low price correlation; low price correlation is
   "moving on its own"; so its order runs against the one trait that predicts what v8 earns (iteration 2): the
   ranking's rank and follow are tied at +0.68. PAXG (gold, correlation 0.15) came 3rd; BTC, ETH, LTC came 22nd, 29th,
   28th. Its assumption "every coin earns the same" fails along the very axis the diversification term rewards.
2. **(a)** v8's returns on two coins are half as correlated as their prices (0.27 against 0.55): the price
   correlations overstate the level of the diversification penalty, but rank the pairs in the same order (r 0.85); a
   second-order fault.
3. **(c)** The cost term varies across coins four times less than v8's Sharpe (0.13 against 0.49): the ranking was in
   practice a diversification ranking, as topic 71 suspected. The cost is still real (v8 loses 0.23 Sharpe to it, sd
   0.12 across coins) and measured with certainty, while the Sharpe spread is mostly noise (with 4.6 years and v8's
   returns 0.27 correlated across coins, about 0.40 of the 0.49 is expected from luck alone).
**Step back.** The ranking is a sound idea with one wrong input: it treats a low correlation with the market as pure
gain, when for v8 it is also a loss of edge. Two ways remain open for a rule that beats the present choice: (1) not a
cut, which costs diversification (iteration 3), but an **entry and exit screen** light enough to keep the list large;
(2) **how many coins**: what one more coin is worth at a 20 % fall, which sets the bar any removal must clear. Next:
(2), then (1).

### Iteration 5: how many coins (`iter5_how_many.py`)
**Hypothesis (before).** With v8's returns 0.27 correlated across coins, the portfolio's swings fall like
√(ρ + (1−ρ)/k): from 7 to 19 coins the worst fall shrinks by about a fifth, so the return at a 20 % fall rises by about
a fifth; above 19 coins the gain flattens (a few points a year per coin added). A coin then earns its place when it
costs less edge than the diversification it brings.
**Expected:** the median return at a 20 % fall rises with k and flattens near 15-20 coins; at the present size one coin
more or less is worth about 0.5 to 1 point a year. If it is still rising steeply at 19: more coins (with a light entry
screen) is the lever, not fewer.
**Read:** random lists of the tested coins and of the pool 28, redrawn at each window start, judged 2022-01 to 2026-08.

**Numbers** (`iter5_how_many.json`; median of 300 random lists, judged 2022-01 to 2026-08; Sharpe / worst fall at the
coin factors / return at a 20 % fall; 10th-90th percentile of the last in brackets):
| k | From the tested coins | From the pool of 28 |
|---|---|---|
| 3 | 1.07 / 16.5 % / 19.5 % (10.0 to 34.9) | 0.84 / 19.2 % / 12.6 % |
| 7 | 1.23 / 14.3 % / 23.3 % (16.8 to 31.2) | 1.01 / 14.9 % / 17.4 % |
| 11 | 1.30 / 13.0 % / 26.0 % (20.6 to 32.9) | 1.09 / 13.6 % / 19.1 % |
| 15 | 1.33 / 12.4 % / 27.4 % (24.1 to 31.6) | 1.10 / 13.0 % / 20.3 % |
| 17 | 1.33 / 12.2 % / 27.9 % (25.3 to 30.4) | 1.10 / 13.2 % / 20.0 % |
| 19 (all tested) | **1.34 / 12.1 % / 28.1 %** | 1.11 / 12.7 % / 20.4 % |
| 28 (all) | | 1.13 / 12.3 % / 21.4 % |
(At the early 2022 reviews fewer than 19 tested coins were eligible: k = 15 to 19 then means all of them.)

**Reading.** As expected: the return at a 20 % fall rises with the number of coins and flattens: +3 points from 7 to
11 coins, +1.4 from 11 to 15, +0.7 from 15 to 19: **about 0.2 to 0.4 point a year per coin at the present size**. The
worst fall stops shrinking near 12 % from 15 coins on (v8's common part dominates). And **any k drawn from the pool of
28 is about 7 points a year below the same k drawn from the tested coins**: what costs is not the number of coins but
which coins (the 9 replay coins).
**Step back.** Two consequences. (1) At 19 coins, a removal costs little diversification (0.2 to 0.4 point), so a light
exit screen needs only a small edge to pay; a halving (iteration 3) costs about 2 points, more than the IC of 0.15
returned. (2) The real question for the live list is the **entry** of new coins: 9 new coins cost about 7 points. A
standard entry and exit screen, relative to the present coins' own traits (no fitted number), is the next test.

### Iteration 6: light screens, relative to the present coins (`iter6_screens.py`)
**Hypothesis (before, written with iteration 5's reading).** A screen that removes only the coins clearly worse than
the present ones on a trait that predicts (follow; the cost in Sharpe units; volume, shown only: found on the judge
part) keeps the list large and removes the weak coins. One rule for every coin: at every window start, a coin is out
when its trait is worse than the present choice's lower percentile p (band 10, 25, 40), measured on the 365 days
before. Applied to the whole pool (entry and exit), or to new coins only (the tested coins always kept).
**Expected:** (a) follow, entry and exit, at p 25: above the present choice at a 20 % fall, luck <= 5 %, across the
band; entry-only screens admit only the new coins that resemble the present ones, so they come close to the present
choice. (b) no screen across its band: the new coins' weakness is not in these traits.
**Read:** pool 28, judged 2022-01 to 2026-08, 300 random lists of the rule's size per row.

**Numbers** (`iter6_screens.json`; Sharpe / return at a 20 % fall; present choice 1.34 / 28.1 %; all 28 1.12 / 21.3 %):
| Screen | p 10 | p 25 | p 40 | Luck at p 25 (Sharpe / at 20 %) |
|---|---|---|---|---|
| follow, entry and exit (coins 18.6 / 15.4 / 12.4) | 1.16 / 22.3 % | 1.27 / **29.0 %** | 1.23 / 28.0 % | 5.0 % / 2.3 % |
| follow, entry only | 1.17 / 22.2 % | 1.21 / 24.5 % | 1.23 / 25.2 % | 5.7 % / 14.7 % |
| costS, entry and exit | 1.21 / 22.8 % | 1.18 / 20.7 % | 1.08 / 19.4 % | 25 % / 40 % |
| costS, entry only | 1.15 / 20.4 % | 1.23 / 22.2 % | 1.27 / 24.2 % | 6 % / 28 % |
| volume, entry and exit (shown only) | 1.25 / 27.9 % | 1.25 / 28.0 % | 1.28 / 26.6 % | 5.7 % / 3.0 % |
| volume, entry only (shown only) | 1.26 / 26.4 % | 1.29 / 28.4 % | 1.29 / 26.1 % | 0 % / 1.0 % |
| follow and costS, entry and exit (coins 15.0 / 9.7 / 5.6) | 1.32 / 26.2 % | **1.45 / 33.4 %** | 1.23 / 25.9 % | 1.0 % / 0.7 % |
| follow and costS, entry only | 1.24 / 23.1 % | 1.31 / 25.5 % | 1.33 / 27.0 % | 0.3 % / 9.0 % |

**Reading.** Outcome (b). Every screen beats random lists of its size (the traits are real: luck 0 to 6 % on most
rows), but **none beats the present choice across its band**: the one row above it (follow and cost at p 25: 1.45 /
33.4 %, 9.7 coins) falls below at p 10 and p 40, so it is a setting, not a rule (change.md's band test). Entry-only
screens stay 1 to 7 points under the present choice: **the new coins that pass a screen still earn less** (the
windows where tested-plus-admitted beat the tested alone: 1 to 3 of 14). So the new coins' weakness is not explained
by their correlation with the market, their cost or their volume.
**Step back.** The present choice keeps winning, and it is itself a rule: the research universe of `common/coins.md`
(a Kraken USD spot market, at least 3 years of data, at least 100,000 USD a day, a perpetual, not at structural risk).
The 9 new coins came from outside it (the venue's futures list; histories from Binance, Kraken spot or futures). Topic
71's "something else" is the unmeasured word: is the gap in the coins (their kind) or in their records (the data
source)? Next: where the gap sits, book by book and on the same days.

### Iteration 7: where the gap between the 9 replay coins and the tested coins sits (`iter7_gap.py`)
**Hypotheses (before):** (i) *luck*: on the same days the gap shrinks to within random splits of the 28 coins; (ii)
*the records*: the gap sits in the coins whose history comes from another source (Binance, Kraken futures) or in the
volume-based books (volume levels differ by source); (iii) *the coins*: the gap is spread over the books and the
sources, and comes with a trait (thin Kraken market, young age).
**Expected:** (iii) most likely, a gap of about 0.5 Sharpe on the same days, luck about 5 %; (ii) if the Binance and
futures coins carry it.
**Read:** pool 28, the same days for all (2023-09-02 to 2026-08-31), before costs.

**Numbers** (`iter7_gap.json`; 2023-09-02 to 2026-08-31, before costs):
| Measure | Tested coins (19) | New coins (9) |
|---|---|---|
| v8's Sharpe per coin, mean | **1.18** | **0.45** (gap 0.73; random splits of the 28 at or above: 0.05 %) |
| by source of the new coins | | Kraken archive (6) 0.49; Binance spot (2) 0.63; Kraken futures (1) −0.10 |
| books lower on the new coins | | 12 of 14 (not the volume books alone: 030-03 0.42 vs 1.19, 001-01 0.53 vs 1.60, 067-02 0.28 vs 1.29, 092-01 0.75 vs 1.29) |
| points per coin, long side / short side | 51.3 / +3.1 | 22.8 / −3.5 |
| traits at 2023-09: correlation with the market, log traded value, age in days | 0.79, 13.8, 1,684 | 0.63, 11.4, 1,199 |

**Reading.** Outcome (iii): **the gap is in the coins, not luck and not the data source.** On the same days it is 0.73
Sharpe (luck 0.05 %), spread over 12 of the 14 books, and the Kraken-archive coins are as weak as the Binance ones.
It sits mostly on the **long side**: v8 earns half as much per coin when long on the new coins (22.8 against 51.3
points). v8 is long most of the time; on a coin whose price drifts down against the market for years (young tokens
with supply still being released, use fading), the long side earns less. The new coins are also younger, thinner on
Kraken, and less market-like; none of these alone separated them (iteration 6).
**Step back.** The unmeasured word is the coin's **own drift against the market**: a slow trait, known before a date
(its return over the past year against the market's), with a business reason tied to v8's long bias. If v8 earns less
on coins that lag the market, a coin's relative strength measured before a date should predict, and a screen on it
should separate the weak new coins. This is cross-sectional momentum, a known crypto effect; it is also what "past
profit" partly carried in iteration 1.

### Iteration 8: the coin's own drift against the market (`iter2_traits.py` rerun with three traits added)
**Hypothesis and business reason (before).** v8 is long most of the time (77 % of its exposure kept before falls; the
long side carries the new coins' gap). On a coin whose price drifts down against the market (supply released over
years, use fading, holders leaving), the long side earns less; the drift persists for months (cross-sectional
momentum, a known effect in crypto). So the coin's return against the market over the past year (rel365; also 180 and
90 days), known at the previous close, should predict what v8 earns on it next. Mechanism: the screen of iteration 6
(out when worse than the present coins' lower percentile), and the half cut of iteration 3, on rel365.
**Expected:** (a) rel365's IC positive on both parts (above +0.1, t above 2), and a screen on it at p 25 above the present
choice across the band (p 10, 25, 40), luck <= 5 %. (b) IC positive but the screen within the present choice's
noise. (c) no IC: the new coins' gap is not their drift either. Prior: (b).
**Read:** as iterations 2, 3, 6 (pool 28, traits on the 365 days before each date, judged after).

**Numbers** (`iter2_traits.json`, rerun: the earlier traits' figures unchanged): mean IC, before 2022 / from 2022 (t):
rel365 +0.03 (0.2) / −0.00 (−0.0); rel180 +0.09 (0.5) / +0.01 (0.2); rel90 +0.05 (0.3) / +0.00 (0.0).
**Reading.** Outcome (c): **a coin's past drift against the market does not predict what v8 earns on it.** The new
coins' weaker long side came from drifts that were not foreseeable from their past drift. No screen was run on it
(an IC of zero cannot pay for the diversification it removes).
**Step back.** Five traits measured, one predicts (follow), and no rule from it beats the present choice. Before
another trait, question the reference itself, word by word: "beats the present choice ... on years not used to
choose". The present choice is the research universe of `common/coins.md`, drawn on 2026-11-26 with **a liquidity test
on the 12 months before that date** (median traded value on Kraken at least 100,000 USD a day) and at least 3 years of
data then. That is information from the end of the judge part: coins that did well in 2022-2026 kept their volume and
passed; coins that faded did not. So the present choice's figure on 2022-2026 is flattered by its own date of choice
(survivorship), and part of the replay coins' gap may be that flattery. Next: the same universe rule applied point in
time (each review with the data before it), to see how much of the present choice's advantage is hindsight, and
whether that rule is the standard one to keep.

### Iteration 9: the universe's rule point in time (`iter9_universe_pit.py`)
**Hypothesis (before).** The present choice is `coins.md`'s universe rule (liquid on Kraken, at least 3 years old)
applied once, in 2026-11, with the last 12 months' volume. Applied at each review with only the data before it, the
same rule (a) keeps most tested coins and few new ones, (b) earns less than the present choice on 2022-2026 (the
hindsight removed), but (c) more than random lists and than all 28: a liquid, mature market is a real, standard and
nameable reason (cheaper, fewer jumps, more market-like). Band: 50,000 / 100,000 / 200,000 USD a day; 2 / 3 / 4 years.
**Expected:** the point-in-time rule 1 to 4 points a year under the present choice at a 20 % fall, several points above
all 28 and the random lists (luck <= 10 %). If it equals the present choice, there was little hindsight.
**Read:** pool 28 (CFX, AXS out of this rule: no Kraken volume history in our files), judged 2022-01 to 2026-08.

**Numbers** (`iter9_universe_pit.json`; judged 2022-01 to 2026-08; Sharpe / return at a 20 % fall; luck against 300
random lists of the rule's size; present choice 1.34 / 28.1 %; all 28 1.12 / 21.3 %):
| Liquidity \ age | 2 years | **3 years (coins.md)** | 4 years |
|---|---|---|---|
| 50,000 USD a day | 1.28 / 27.3 % (18.8 coins; luck 2.3 %) | 1.41 / 29.4 % (15.1; 3.7 %) | 1.36 / 29.0 % (11.2; 4.0 %) |
| **100,000 (coins.md)** | 1.31 / 28.2 % (18.4; 2.3 %) | **1.45 / 30.5 %** (14.8; 1.3 %) | 1.40 / 31.0 % (11.0; 5.3 %) |
| 200,000 | 1.24 / 26.5 % (17.3; 6.7 %) | 1.40 / 29.9 % (14.1; 2.0 %) | 1.40 / 32.5 % (10.6; 2.0 %) |
Picks at 100,000 and 3 years: 6 coins in 2022-01 (BTC ETH LTC XRP BCH ADA), 12 by 2023-09, 16 in 2024, 22 from
2025-09 (all 19 tested coins and ICP, PAXG, QNT; ARB from 2026-05). New coins held: 1.5 on average.

**Reading.** Not the expected outcome: the point-in-time rule does not fall below the present choice, it **beats it**,
with fewer coins: at the coins.md setting 1.45 / 30.5 % against 1.34 / 28.1 % (+2.4 points a year at a 20 % fall), luck
1.3 %; 6 of the 9 cells are above; every cell at 3 or 4 years is above, every cell at 2 years is not. So the hindsight in
the present choice is not what flatters it; what pays is **the age threshold**: the rule kept out, in 2022 and 2023,
the coins that were then under 3 years old (AAVE, AVAX, CRV, DOT, FIL, GRT, INJ, LDO, NEAR, then the replay coins),
and those years were the young coins' worst. Its settings were fixed by `coins.md` (2026-11-26) for data reasons, not
from these results, so the 3-year cell was not chosen on the judge part; but the band on the age (2, 3, 4 years) is
not all above: by change.md's test it is a setting until the age effect is shown on the other part too.
**Step back.** A practitioner would ask: is "a coin's first years are bad for v8" a fact of the coins or of 2022-23? It
has a business reason (a young coin's price is still being discovered: listing pumps then long bleeds, team and early
investors' tokens released over 1 to 4 years, few holders), so it should show before 2022 too, on the coins that were
young then. Next: v8's earnings by the coin's age, on both parts, and the age rule alone.

### Iteration 10: v8 on young coins, both parts; the age rule alone (`iter10_age.py`)
**Hypothesis and business reason (before).** A coin's first years are its price discovery: a listing pump then a long
bleed, the team's and early investors' tokens released over 1 to 4 years (steady selling), few holders and thin
order books. v8's strategies (trend continuation and rebound, found on mature markets) are long most of the time:
on a young coin they buy rises that are distribution and rebounds that keep falling. So v8 earns less on coins under
about 3 years old, in every period, and the rule "trade a coin once it is 3 years old" is the standard form (as an
index requires a listing history).
**Expected:** (a) young coins (under 3 years) below the older ones in the same window on both parts (mean excess
negative, t below −2 on at least one part and negative on the other), and the age rule above all eligible coins on
both parts across Y = 2.5 to 4. (b) only from 2022: the effect is 2022-23's (the 2021 coins' collapse), not a lasting
fact; the rule is then a setting. Prior: (a) weakly; before 2022 few coins were young and eligible.
**Read:** (A) pool 28 + ZEC, XMR, coin-windows 2017-01 to 2026-05; (B) pool 28, reviews from 2018, judged 2018-2021
and 2022-2026-08.

**Numbers** (`iter10_age.json`, panel `iter10_age_panel.csv`; and iteration 9's per year):
| Measure | Before 2022 | From 2022 |
|---|---|---|
| (A) excess return at the coin factors, points a year, by age: under 2 / 2-3 / 3-4 / 4 and more | −8.3 (13) / +6.8 (18) / +5.6 (14) / −2.7 (35) | +1.9 (18) / −4.0 (60) / +0.5 (64) / +1.8 (200) |
| (A) young (under 3) minus old, per window | −4.7, t −0.6 (10 windows, 50 % negative) | −4.7, t −0.7 (13 windows, 69 % negative) |
| (B) "traded once Y years old", alone, Y = 2 / 3 / 4 (at a 20 % fall; present choice / all) | 149 % / 122 % / 117 % (all 122 %; 3 to 5 coins) | 24.1 % / 26.9 % / 28.4 % (28.1 % / 21.3 %) |
| Iteration 9's rule (100,000 USD, 3 years), Sharpe by year: rule / present choice | | 2022 **0.75 / 0.24**; 2023 2.65 / 2.74; 2024 2.71 / 2.48; 2025 −0.08 / −0.19; 2026 −0.05 / 0.09 |

**Reading.** Outcome (b): **the age effect is 2022's, not a lasting fact.** Young coins earn less in both parts on
average (−4.7 points) but with t −0.6 and −0.7; before 2022 there were too few eligible coins (3 to 5) for the rule to
mean anything; the age rule alone does not beat the present choice from 2022 (26.9 % against 28.1 % at 3 years). And
iteration 9's gain comes from one year: in 2022 the point-in-time rule held only the 6 old coins (BTC, ETH, LTC, XRP,
BCH, ADA) while the 2020-21 coins collapsed (Sharpe 0.75 against 0.24); in the other years it is level with the present
choice or below. One year carries it: a setting, not a rule to propose.
**Step back.** The cuts and screens keep landing within the noise of 14 windows and about 20 coins. The aspects not
yet measured: (1) **coins never used**, to check on unseen coins what was found on the judge part (volume): engine
time on the 7 coins `coins.md` left out for liquidity (COMP, ETC, OCEAN, SNX, STORJ, XTZ, YFI), v8's 11 daily books
(launched 00:34 UTC, `engine_illiquid.py`); (2) **a tilt instead of a cut**: every coin kept (diversification intact),
the coin's money leaning on the trait that predicts (follow); (3) **coin choice or sizing**: the reasoning layer's
"moving on its own" is a 60-day, day-by-day state; is its information in the slow part (a coin's character: a coin
choice) or in the fast part (a coin's moment: a sizing)?

### Iteration 11: a tilt instead of a cut (`iter11_tilt.py`)
**Hypothesis (before).** Iterations 3 and 5: the information in "follows the market" (IC about 0.15) is smaller than
the diversification a cut removes. A tilt keeps every coin (diversification nearly intact) and moves money toward the
coins that move with the market: weight = follow^p, averaging 1. Business reason: as iteration 3 (v8's trends are the
market's flows); the mechanism is standard (one formula, no threshold).
**Expected:** (a) the tilt at p = 1 above the equal weights of the same list by 0.5 to 1.5 points a year at a 20 % fall,
luck (shuffled weights) at or under 10 %, the band (p 0.5, 1, 2) all above; (b) within noise: the tilt's gain is too
small to see in 14 windows. Prior: (b) with a positive sign. The cost tilt (1/costS^p) expected about neutral.
**Read:** the present choice and the pool 28; weights at each window start from the 365 days before; judged
2022-01 to 2026-08.

**Numbers** (`iter11_tilt.json`; judged 2022-01 to 2026-08; Sharpe / return at a 20 % fall; luck = shuffled weights at
or above):
| Tilt | Present choice: tilt / equal | luck | Pool 28: tilt / equal | luck |
|---|---|---|---|---|
| follow^0.5 / ^1 / ^2 | 1.34 / 27.9 %; 1.33 / 27.8 %; 1.33 / 27.5 % against 1.34 / 28.1 % | 55 to 63 % | 1.12 / 20.7 %; 1.13 / 21.0 %; 1.14 / 21.8 % against 1.12 / 21.3 % | 35 to 76 % |
| 1/costS^0.5 / ^1 / ^2 | 1.33 / 26.9 %; 1.30 / 25.3 %; 1.20 / 21.6 % | 80 to 87 % | 1.14 / 20.9 %; 1.13 / 19.5 %; 1.05 / 16.7 % | 61 to 74 % |
**Reading.** Outcome (b), and flatter than expected: **a tilt on follow does nothing** (±0.6 point, luck above 35 %).
Inside the present choice the coins' correlations with the market are close (0.70 to 0.88 but TRX 0.44), and
iteration 4 found no link inside the tested coins (0.08): follow's information sat between the tested and the new
coins, not among the tested ones. **Moving money away from costly coins loses** (−1 to −6 points): the costly coins
(GRT, ATOM, ALGO, TRX) earn enough before costs; the cost is already charged, and the diversification they bring is
worth more than the cost saved.
**Step back.** The present choice is hard to improve by any reading of its own coins. What it means: for v8, the
tested coins are alike; the choice that mattered was **which universe** (tested coins against the ranking's new ones).
Next: (1) iteration 12, coin choice or sizing; (2) iteration 13, the unseen illiquid coins (engine running).

### Iteration 12: "moving on its own": the coin's character or its moment? (`iter12_slow_fast.py`)
**Hypothesis (before).** The reasoning layer's t −14 was read on a 60-day correlation, day by day. If the information
is in the coin's character (the 365-day correlation), it is a coin choice; if it is in the moment (the 60-day value
against the coin's own usual), it is a sizing (a scale on a coin-day, judged by change.md), not a coin choice; it
cannot be a strategy's job here (rule R4: held strategies never change).
**Expected:** the slow part carries the cross-section (IC about 0.1 to 0.2, as iteration 2); the fast part predicts
within a coin (a month when a coin decouples from the market is a worse month for v8: mean within-coin correlation
above 0.05, t above 2) → the reasoning layer's finding is mostly a sizing question. Or the fast part says nothing →
it is a character, and iterations 3, 6, 11 already show a coin choice on it does not pay.
**Read:** pool 28, month starts 2018-01 to 2026-07, the month after.

**Numbers** (`iter12_slow_fast.json`, panel `iter12_panel.csv`; mean monthly IC, t over the months):
| Part | slow (365 days) | 60-day (the reasoning layer's) | fast (60-day less slow) | within coin: fast / 60-day |
|---|---|---|---|---|
| before 2022 (23 months, 4 to 12 coins) | +0.16 (1.6) | +0.17 (2.0) | +0.02 (0.3) | −0.13 (t −1.9, 7 coins) / +0.01 |
| from 2022 (55 months, 12 to 28 coins) | +0.03 (0.8) | +0.04 (1.3) | +0.04 (1.3) | +0.06 (t 2.3, 28 coins) / +0.03 |
**Reading.** Neither expected outcome cleanly. At a month's horizon the slow part predicts before 2022 and barely after
(0.03); the fast part's within-coin sign flips between the parts (−0.13, then +0.06). So **the reasoning layer's
"moving on its own" (t −14) describes where v8's loss sits in the market's falls, not a lasting edge on a coin's net
result**: it is not a coin choice (the slow part does not pay: iterations 3, 6, 11, and 0.03 from 2022), and as a
sizing it has a weak and unstable prior (the fast part). The right owner, if anyone tests it, is a coin-day scale
judged by `change.md` on the whole path (a sizing), never a strategy change (R4); this measure does not recommend it.
**Step back.** Every reading of the coins the work already has lands on the same picture: for v8, the coins of the
research universe are alike, the ranking's coins were worse, and nothing measured before a date separates them well
enough to pay for the diversification a cut removes. The aspect still untested: **coins never used**, so a finding
made on the judge part (volume) can be checked on other coins, and the "universe" effect itself can be tested
(were the replay coins worse because they are outside the universe's liquidity, or by chance?).

### Iteration 13: the ranking removed, enhanced, or used inside the tested coins (`iter13_ranking_variants.py`)
**Step back.** The operator's words on the ranking: "either we remove it, we enhance it, or we use it". Iteration 4
explained its fault; this tests the three options point in time with the formula unchanged except its inputs.
**Hypotheses (before).** (1) The ranking as built (price correlations) on the pool of 28 reproduces topic 71: it takes
the low-correlation coins and earns less than the present choice. (2) Enhanced (v8's own return correlations, about
half the price ones): diversification looks larger, the score peaks later (more coins), and the order depends less on
the market-following trait, so it earns more than (1). (3) Used inside the tested coins: with one expected Sharpe for
all, it only removes the coins whose cost outweighs their diversification; expected close to the present choice (the
cost tilt of iteration 11 says removing costly coins does not pay).
**Expected:** (1) below the present choice by several points; (2) between (1) and the present choice; (3) level with
the present choice (±1 point). If (3) is above with luck <= 5 %: "use it inside the tested coins" is the rule.
**Read:** pool 28 and the tested coins; inputs from the 365 days before each window start; judged 2022-01 to 2026-08.

**Numbers** (`iter13_ranking_variants.json`; judged 2022-01 to 2026-08; Sharpe / return at a 20 % fall; luck = random
lists of the cut's size at or above; present choice 1.34 / 28.1 %):
| Variant | Coins kept (new) | Ranking | Random lists of its size, median | Luck | Windows above the present choice |
|---|---|---|---|---|---|
| as built (price correlations), pool 28 | 5.2 (1.7) | **0.70 / 10.2 %** | 0.94 / 15.1 % | 85 % / 77 % | 4 of 14 |
| enhanced (v8's correlations), pool 28 | 8.6 (2.9) | 0.82 / 11.7 % | 1.05 / 18.0 % | 90 % / 89 % | 6 of 14 |
| as built, inside the tested coins | 5.2 | 0.89 / 15.6 % | 1.19 / 22.6 % | 93 % / 84 % | 4 of 14 |
| enhanced, inside the tested coins | 7.4 | 1.05 / 22.2 % | 1.22 / 24.1 % | 84 % / 61 % | 6 of 14 |
At the last review (2026-05) the order starts CFX, PAXG, FIL, QNT, TRX (as built, pool 28) and DOGE, XRP, FIL, BCH, TRX
(enhanced, tested); BTC, ETH, ADA, AVAX come late in every variant.

**Reading.** Worse than expected, and clear: **the ranking picks worse coins than chance**, in all four variants (its
lists sit below 61 to 93 % of random lists of the same size), and **its cut is too small** (the score peaks at 5 to 11
coins, where iteration 5 shows the return at a 20 % fall still rising to 19 coins and more). Enhancing it (v8's own
correlations) or using it inside the tested coins does not repair it: in every variant the first coins are the ones
least like the market, and those are the ones v8 earns least on. Both of its parts fail for one reason: its assumption
"every coin earns the same before costs" is false precisely along the diversification axis it optimises (iteration
4), so the formula converts a real diversification gain into a selection of weaker coins, and stops early because it
counts on an edge the low-correlation coins do not have.
**For topic 71 (the operator's three options):** *remove* it as a chooser of coins; neither *enhance* (v8's
correlations) nor *use inside the tested coins* repairs it. What is worth keeping from it: the measured cost per coin
(a reading, and the input of the live backtest's charge), and the hard filters.
**Step back.** The rule question is now narrower: the measured evidence says take all the coins of the research
universe (as many as qualify), not a ranked subset. The open question is the universe's own boundary: which new coins
may enter. Next: iteration 14, the unseen illiquid coins (does a coin outside the universe's liquidity earn less, on
coins never used to find it?).

### Iteration 14 (prepared; engine running): v8 on 7 coins no step has used (`engine_illiquid.py`, `iter14_unseen_illiquid.py`)
**Step back.** The one sharp fact is the replay coins' gap (iteration 7: 0.73 Sharpe on the same days, luck 0.05 %),
but those 9 were picked by the ranking (low correlation with the market), so the gap could be the ranking's selection
rather than "outside the universe". And volume, the strongest trait, was found on the judge part. Coins never used by
any step answer both: COMP, ETC, OCEAN, SNX, STORJ, XTZ, YFI, the coins `coins.md` left out on 2026-11-26 for liquidity
(14,000 to 82,000 USD a day), chosen by a rule fixed before tonight.
**Hypothesis and business reason (before).** A thin market prints noisy closes and gaps; v8's signals read closes
and volumes, so on a thin market they read noise, and the moves they bet on are less often the market's flows. So v8
earns less on the 7 illiquid coins than on the tested ones (the universe's liquidity rule has a reason beyond costs),
and a coin's traded volume ranks v8's result across all coins, the unseen ones included.
**Expected:** (a) the 7 below the tested coins before costs (gap 0.3 Sharpe or more, luck <= 10 %), volume's rank
correlation with v8's Sharpe positive with the 7 included; (b) the 7 level with the tested coins: the replay coins'
gap was the ranking's selection, not liquidity.
**Read:** v8's 11 daily books (75 % of its weight; the 7 have daily files only) on the pool 28 and the 7, before
costs; from 2022 and all days.

**Data-use check of the 7 (written before reading their records; the designer's check, 00:41).** COMP, ETC, OCEAN,
SNX, STORJ, XTZ, YFI: `common/coins.md`, "The universe", rule 3 ("Left out on 2026-11-26 by rule 3: STORJ, OCEAN, YFI,
SNX, COMP, ETC, XTZ"): outside the universe, so in no group (neither final nor portfolio); the present final draw is
XLM, SOL, DASH, UNI, LINK, FET, SHIB (`coins.md`, "The draw of 2026-11-26"; `coins.py` FINAL), none of the 7; the final
coins of v8's used final test are these same 7 final coins, not read here. `data_use.md` forbids reading only the final
group before the final test; it gives coins outside the universe no role, so reading them for a measure is allowed and
said here. No coin in doubt.

### Iteration 15: how much of the coins' differences is real? (`iter15_alike.py`)
**Hypothesis (before).** If, inside the tested coins, the halves' reliability is near 0, the coins are alike for v8
and no rule can choose among them (every cut costs diversification for nothing); the pool's reliability is higher (it
holds the replay coins' gap).
**Expected:** tested coins: odd-against-even-month correlation under 0.3, real spread under 0.2 Sharpe; pool 28:
higher (0.3 to 0.5).
**Read:** pool 28 and the tested coins, odd and even months, from 2022 and all days.

**Numbers** (`iter15_alike.json`; Sharpe after costs per coin; r = correlation across coins between the two halves of
the months; reliability for the whole span by Spearman-Brown from the median r of 300 random month splits):
| Coins, span | odd vs even months r (luck: label shuffles) | median r, random splits | Observed spread (sd) | Real spread, estimated |
|---|---|---|---|---|
| tested 19, from 2022 | 0.47 (2.0 %) | **0.15** | 0.43 | **0.22** |
| pool 28, from 2022 | 0.44 (1.3 %) | 0.32 | 0.53 | 0.37 |
| tested 19, all days | 0.69 (0.05 %) | 0.41 | 0.48 | 0.37 (mixes years: old coins carry the bull years) |
| pool 28, all days | 0.69 (0 %) | 0.53 | 0.61 | 0.51 |

**Reading.** Between the two expected outcomes. Inside the tested coins from 2022 the coins are **not quite alike**:
about a quarter of the spread is real (a real sd of about 0.22 Sharpe around a mean of 0.86), three quarters is luck.
In the pool of 28 the real share is larger (0.37), mostly the replay coins' gap. So there is something to choose,
but small, and nothing measured before a date has caught it (follow, cost, volume, age, drift; the past result only
weakly, iteration 1). A choice by past result would fit mostly luck (three quarters of what it sees), and topic 69
rules it out.
**Step back.** The picture is stable. The aspects left: (1) the unseen illiquid coins (engine); (2) more of the
venue's coins (asked of the designer: their price files would go into `trading-bot/local_data/`).

### Iteration 16 (fixed before any fetch, 00:45 UTC): topic 71's "pure luck", on 18 more coins of the venue
**The designer's yes (00:42), its conditions kept:** the price files and `coverage.yaml` changes stay uncommitted in
the working tree and are restored (git checkout, delete) before the last push; the records go to the git-ignored
`records/` here; only summaries are committed; the costs are the replay's measured ones (`coins.csv`); a refused host
is noted, not worked around.
**The coins, each checked against `common/coins.md` (none is a coin of the present final draw XLM, SOL, DASH, UNI,
LINK, FET, SHIB):** the ranking's coins 26 to 57 that are not yet read here: OP, SAND, DYDX, QTUM, JASMY, FLOW, GALA,
STX, MANA, CHZ, EGLD, LPT, SUSHI, RUNE, ENS, IMX, APE, CVX (18). Status: **MANA is in the universe** by `coins.md`'s
rule of 2026-11-28 (it enters the portfolio group, "applied the next time the common records are rerun"): a portfolio
coin, readable; **the 17 others are outside the universe** (not liquid enough on Kraken spot, or not testable on half
the check-half windows, `universe_measure_2026-11-28.csv`): in no group, readable. The 7 illiquid coins of iteration
14 join them in the test (outside the universe, rule 3).
**Books and years:** v8's 11 daily books (the 4 hourly or four-hour books are left out for every coin of this test, so
the comparison is like for like and the engine time fits the night), each coin on the research windows its data
allows (2016 to 2026-08, the usable-window rule).
**What "pure luck" predicts, and the test (fixed now):** for each coin outside the universe, the tested coins'
Sharpes on exactly that coin's days (19 values, daily books, after the measured costs) give its rank among 20. If the
replay coins' gap was luck, the outside coins rank like a random coin: mean rank percentile 0.5 (the luck figure: the
share of 10,000 draws of independent uniform ranks with a mean at or below the observed). Outcomes: (a) **luck**: the
outside coins' mean percentile between 0.4 and 0.6, luck above 10 %; (b) **outside the universe earns less**: mean
percentile under 0.35, luck at or under 1 %; (c) **the ranking's selection**: the 18 (the ranking's later coins) near
0.5 while the 9 replay coins (its first) sit low. Also read: the gap in Sharpe against the tested coins on the same
days; volume's rank correlation with v8's Sharpe across all coins (iteration 2's finding, on coins not used to find it).

(The table of every rule tried, first written here at 00:50, is kept up to date at the end of this record.)

### Iteration 18: a list fixed with windows 1-18, judged unchanged on 19-32 (`iter18_fixed_split.py`)
**Step back.** Every rule so far was reviewed at each window start. The night plan's simplest design is a list fixed
once with what was known at 2021's end and never changed: no review can then adapt to the judge years.
**Expected (before):** as iterations 3 and 6: the better half by follow above random halves but not above all eligible
coins; the other traits within luck. If a half beats all eligible coins with luck <= 5 %, the trait survives the
strictest split.
**Read:** the pool coins eligible at 2022-01-01 (365 days of record before), traits on 2021, judged 2022-01 to 2026-08.

**Numbers** (`iter18_fixed_split.json`; 12 coins eligible at 2022-01-01: ADA ALGO ATOM BCH BTC DOGE ETH LTC TRX XRP and
BAT, PAXG; Sharpe / return at a 20 % fall, 2022-01 to 2026-08; luck = 2,000 random halves at or above):
| List fixed at 2022-01-01 | Coins | Result | Luck |
|---|---|---|---|
| all 12 eligible | 12 | 1.32 / 34.7 % | |
| the tested 10 among them | 10 | 1.37 / 30.2 % | |
| random half, median | 6 | 1.20 / 24.7 % | |
| better half by follow | LTC ETH BCH BTC TRX ALGO | 1.30 / 26.9 % | 32 % / 41 % |
| by past result | ADA ETH BTC DOGE LTC TRX | 1.60 / 43.7 % | 3.7 % / 5.9 % |
| by cost | DOGE XRP ADA ETH BCH LTC | 1.40 / 32.3 % | 22 % / 24 % |
| **by traded volume** | BTC ETH ADA XRP DOGE LTC | **1.59 / 46.4 %** | **4.4 % / 3.5 %** |
| by calm (low vol) | PAXG BTC ETH LTC TRX ADA | 1.53 / 33.4 % | 7 % / 22 % |
| by age | BTC LTC ETH XRP BCH ADA | 1.45 / 34.1 % | 15 % / 21 % |
**Reading.** Not the expected outcome for follow (within luck here), and a sign for **volume**: the 6 most traded coins
at the end of 2021 (BTC, ETH, ADA, XRP, DOGE, LTC), held unchanged for 4.7 years, beat all 12 (46.4 % against 34.7 % at
a 20 % fall), luck 3.5 %; the past result picks almost the same coins (5 of 6). Caveats: six traits tried (one passing
at 5 % is expected by chance a third of the time); volume was picked for this test after iteration 2 showed it from
2022; one fixed list, 12 coins.
**Step back.** Volume ("the coin's market is deep and widely traded") is the trait the evidence keeps pointing to:
iteration 2 (IC +0.21, t 4.3 from 2022), iteration 6 (screens level with the present choice, luck 0 to 3 %), this fixed
list, and the universe boundary itself (liquidity). Its clean test is on coins never used to find it (iteration 16,
engine running). Next: the cut by volume reviewed over time, across its band (iteration 19).

### Iteration 19: the most traded coins, as a reviewed cut and as a fixed list, across the band (`iter19_volume_cut.py`)
**Hypothesis and business reason (before).** v8's signals read closes and volumes; on a deep, widely traded market the
close is the market's price (not a thin print), moves are carried by broad flows (they continue), and the cost is low.
So the most traded coins should earn more for v8. Mechanism: as an index's liquidity screen, keep the most traded
share s of the eligible coins at each review (band s = ⅓, ½, ⅔).
**Expected:** (a) above the present choice across the band, luck <= 5 %: a candidate rule (with the caveat that volume
was seen on the judge part); (b) only some settings: a sign; (c) below: iteration 18's fixed list was luck.
**Read:** the tested coins and the pool (CFX, AXS out: Binance volume); window and yearly reviews; judged 2022-01 to
2026-08.

**Numbers** (`iter19_volume_cut.json`; judged 2022-01 to 2026-08; Sharpe / return at a 20 % fall; luck against random
lists of the cut's size):
| Cut by traded volume | ⅓ | ½ | ⅔ | Present choice |
|---|---|---|---|---|
| window review, tested coins | **1.62 / 49.5 %** (luck 0.7 % / 0.3 %) | 1.36 / 26.5 % (25 % / 38 %) | 1.35 / 29.7 % (35 % / 22 %) | 1.34 / 28.1 % |
| window review, pool 26 | 1.50 / 37.8 % (0 % / 0.7 %) | 1.39 / 28.2 % (2.3 % / 4.3 %) | 1.33 / 28.8 % (1.0 % / 1.3 %) | 1.34 / 28.1 % (all 26: 1.10 / 20.2 %) |
| yearly review, tested coins | **1.77 / 65.8 %** (0 % / 0 %) | 1.47 / 30.1 % (17 % / 35 %) | 1.31 / 25.9 % (62 % / 72 %) | 1.39 / 29.8 % |
| yearly review, pool 26 | 1.61 / 38.7 % (0.7 % / 3.7 %) | 1.37 / 31.0 % (5 % / 7 %) | 1.44 / 32.6 % (0.3 % / 1.7 %) | 1.39 / 29.8 % |
| fixed at 2022-01, tested coins | 1.80 / 65.4 % (BTC ETH ADA; 3.6 % / 4.2 %) | 1.92 / 66.6 % (+XRP DOGE; 0.4 % / 0.4 %) | 1.39 / 32.5 % (+LTC ATOM; 30 % / 35 %) | all 10: 1.37 / 30.2 % |
Per year, the ⅓ cut (window review, tested) against the present choice: 2022 0.70 / 0.24; 2023 2.24 / 2.74; 2024 2.68 /
2.48; 2025 **1.31 / −0.19**; 2026 0.11 / 0.09; worst fall at the coin factors 8.8 % against 12.1 % (fewer coins, yet a
smaller fall). Its coins: BTC, ETH, ADA (2022), then BTC, ETH, XRP, DOGE, ADA, LTC or AVAX (2024 to 2026).

**Reading.** Outcome (b), with a strong first cell: **the few most traded coins (BTC, ETH, then ADA, XRP, DOGE) earn
far more for v8 than the rest**, and hold up in the bad years (2022, 2025), with a smaller fall; but the band fails
(at ½ and ⅔ the cut is level with the present choice): the effect is in the top 3 to 6 coins, not a slope across all
coins. By change.md's band test it is a setting, not yet a rule. Iteration 1's persistence (BTC, ETH every year) and
iteration 18's fixed list are the same fact seen three ways.
**Step back.** Two readings compete, and they lead to different rules: (i) *the largest markets suit v8* (a business
fact about the coins: deep, market-carried, calmer moves in falls) → a count rule, "the N most traded coins", like an
index of the largest; (ii) *the strategies fit the coins they were found on*: the explore half (2016-2021, the only
data the analysts read) showed only BTC, LTC, XRP, BCH, ETH, ADA, ATOM, ZEC, XMR (`data_use.md` 1.4); the top-volume
coins are mostly those. If (ii), "the most traded" is a stand-in for "seen in the explore half", and the gap would
also show on DOGE, AVAX (never in the explore half, yet in the cut) as weaker than BTC, ETH. Next: the count rule
across a band of N (iteration 20), then (i) against (ii).

**Numbers** (`iter20_top_n.json`; window reviews; judged 2022-01 to 2026-08; Sharpe / return at a 20 % fall (worst fall
at the coin factors); present choice 1.34 / 28.1 % (12.1 %); luck against 300 random lists of N):
| N most traded | Tested coins | Luck | Pool 26 | Luck |
|---|---|---|---|---|
| 3 | **1.81 / 62.9 %** (8.6 %) | 0 % / 0 % | the same coins | 0 % |
| 4 | 1.68 / 42.4 % (10.7 %) | 1.0 % / 2.0 % | the same | 0.3 % / 0.7 % |
| 5 | **1.79 / 61.7 %** (7.9 %) | 0.7 % / 0.3 % | the same | 0 % |
| 6 | 1.59 / 46.9 % (8.8 %) | 5.7 % / 1.7 % | the same | 0 % |
| 8 | 1.53 / 39.4 % (10.1 %) | 3.0 % / 3.3 % | 1.52 / 39.0 % | 0 % |
| 10 / 12 / 14 | 1.29 / 26.0 %; 1.31 / 26.1 %; 1.33 / 28.5 % | 43 to 52 % | 1.28 to 1.31 / 25.7 to 27.0 % | 2 to 8 % |
| controls, top 4 / 6 / 9 by: calm (low vol) | 53.1 / 35.6 / 28.4 % | | 68.9 / 49.8 / 26.6 % | |
| past result | 43.1 / 39.6 / 26.2 % | | 40.3 / 37.2 / 25.4 % | |
| age | 41.3 / 37.5 / 28.7 % | | the same | |
| follow (most market-like) | 16.4 / 13.6 / 23.7 % | | 15.2 / 16.0 / 19.0 % | |
Per year, top 5 against the present choice (Sharpe): 2022 0.66 / 0.24; 2023 2.45 / 2.74; 2024 3.02 / 2.48; 2025 **1.50 /
−0.19**; 2026 0.33 / 0.09: above in 4 of 5 years, 10 of 14 windows.

**Reading.** Outcome (a) for a count: **the 3 to 8 most traded coins beat the present choice at every N, with luck at or
under 3 % at a 20 % fall, and a smaller worst fall**; from 10 coins on the cut is level with the present choice. A band
around N = 5 (by change.md's rule for a length, ⅔, 1 and 3⁄2: 3, 5, 8) is all above: 62.9 %, 61.7 %, 39.4 % against
28.1 %. The coins are the largest markets: BTC, ETH, XRP, DOGE, ADA, then LTC, AVAX. Calm, old and past-result lists
pick mostly the same coins and do well too; "most market-like" does not (it picks LTC, BCH, ATOM-type coins). And it
is **not "the coins the strategies were found on"**: of the explore half's coins, LTC (0.24 from 2022) and ATOM (0.03)
are among the weakest, BCH 0.68; the never-explored AVAX (1.16), NEAR (1.56), DOGE (1.06) earn as much as XRP (1.16) or
ADA (1.20) (iteration 4's table): what lines up is the size of the market.
**Caveats (written now):** volume was chosen as the trait after iteration 2 showed it on the judge part; many cuts were
tried tonight (this table alone: 8 counts x 2 pools + controls); 5 coins is a concentrated book (an event on one large
coin weighs a fifth); funding is not charged yet (BTC and ETH longs pay the most funding).
**Step back.** Before calling it a rule: (1) does it hold on the choice part too (2018-2021, where it could not have been
fitted to the judge years)? (2) what does funding take off? (iteration 21). (3) on coins never used (iteration 16:
volume against v8's Sharpe on the outside coins).

### Iteration 21: the top-N rule on the choice part, and after funding (`iter21_top_n_checks.py`)
**Expected (before):** (1) on 2018-2021 the top N by volume above all eligible coins too, or no test possible (4 to 12
coins eligible, the top N being most of them); (2) funding takes 1 to 3 points off the top-N list (its coins pay the
most), the gap stays.
**Numbers** (`iter21_top_n_checks.json`): (1) 2018-2021, coins eligible 3 to 5: top 3 2.40 / 139.9 % against all 2.43 /
123.1 % (luck 21 %); top 4 to 12 equal to all (the cut is nearly all the coins). (2) Funding from 2022, points a year
per coin at its own size: LTC 1.42, BTC 1.31, ETH 1.16, XRP 1.02, DOGE 1.02, ADA 0.89, NEAR 0.76, AVAX 0.74, AAVE 0.72,
the others 0.12 to 0.55. After costs and funding, from 2022: top 3 1.70 / 56.6 %, top 4 1.58 / 38.6 %, **top 5 1.69 /
54.6 %**, top 6 1.48 / 41.4 %, top 8 1.44 / 35.4 %, top 12 1.23 / 23.8 %, against the present choice **1.27 / 26.1 %**
(luck 0 to 4 % for N 3 to 8).
**Reading.** (1) **No test is possible on the choice part**: before 2022 only 3 to 5 tested coins had a year of record,
and they were already the large ones; the rule is therefore supported by the judge years only. (2) Funding costs the
large coins most (1 to 1.4 points a year at their own size) but leaves the gap intact (top 5: 54.6 % against 26.1 %).
**Step back.** A cut to 5 coins is a large change of the live book on evidence from one span of years. A practitioner
would first ask how much of the gain a gentler form keeps: every coin kept, the money leaning toward the most traded
(iteration 22).

### Iteration 22: lean on the most traded coins, every coin kept (`iter22_volume_tilt.py`)
**Hypothesis (before).** If the most traded coins earn more for v8, a tilt toward them keeps most of the gain and
keeps the diversification and the coins' count (a smaller change of the live book). Weights: rank^p (p 1, 2, 3), or
proportional to the traded value (the index way) or its square root.
**Expected:** rank^1 +1 to 3 points at a 20 % fall over equal weights; steeper tilts nearer the top-5 cut (40 to 60 %);
luck (shuffled weights) under 5 % for p >= 2.
**Numbers** (`iter22_volume_tilt.json`; judged 2022-01 to 2026-08; Sharpe / return at a 20 % fall (worst fall); luck =
the same weights shuffled among the coins, at or above; "top weight" = the largest coin's share of the money at the
last review):
| Weights | Tested coins, after measured costs | Luck | Top weight | Pool 26 | Tested, after costs and funding |
|---|---|---|---|---|---|
| equal (the present way) | 1.34 / 28.1 % (12.1 %) | | 5 % | 1.15 / 22.9 % | 1.27 / 26.1 % |
| rank^1 | 1.45 / 34.4 % (10.6 %) | 3.7 % / 2.3 % | 10 % | 1.38 / 32.5 % | 1.37 / 31.2 % |
| rank^2 | 1.56 / 41.2 % (9.7 %) | 1.3 % / 1.7 % | 15 % | 1.49 / 37.6 % | 1.47 / 36.9 % |
| rank^3 | 1.65 / 47.4 % (9.1 %) | 0 % / 0 % | 19 % | 1.58 / 42.8 % | 1.55 / 42.7 % |
| square root of the traded value | 1.65 / 45.1 % (9.8 %) | 2.0 % / 0.7 % | 26 % | 1.61 / 46.0 % | 1.54 / 40.8 % |
| the traded value (as an index by size) | 1.67 / 49.6 % (10.3 %) | 0.7 % / 1.3 % | 49 % | 1.66 / 49.5 % | 1.55 / 44.6 % |

**Reading.** Outcome as expected, stronger: **every lean toward the most traded coins beats equal weights, the gain
grows with the lean, luck 0 to 4 %, after costs and after funding, on both pools**, with a smaller worst fall. This is
the band test passed on the strength of the lean (p 1, 2, 3 all above), and every coin is kept. The cut to 5 coins
(iteration 20) is the extreme of the same fact. The same caveat holds: the trait was noticed on these years.
**Step back.** What is "most traded" standing for? A coin's market size (its depth, its share of the market's money):
the index world weights by it for the same reasons (capacity, cost, stability). For v8 the evidence says the money is
better spent on the largest markets. Whether it is a coin choice or a sizing: a weight per coin is the coin's money
(`sizing.md`'s coin factor times a lean), so it is a sizing of the coin choice: the list stays the present one (or
grows), the money leans. The independent check is the unseen outside coins (iteration 16, engine running).

### Iteration 23: the lean in the judge's frame, all years and the judge part (`iter23_judge_frame.py`)
**Step back.** Iterations 20 to 22 scaled each list to a 20 % fall on 2022-2026 itself. The judge (`change.md`) sizes a
portfolio from its worst fall over all years and asks for a higher return at that size on all years AND on the judge
part, at every setting of the band. Before 2022 only 3 to 12 tested coins had a record, mostly the large ones, so the
lean changes little there; it must at least not lose.
**Expected (before):** every lean and top N above equal weights from 2022 (as before, a few points less after the
all-years sizing); on all years above or level; 2018-2021 level (few coins).
**Read:** the tested coins and the pool 26, reviews from 2018, 2018-01 to 2026-08.
**Numbers** (`iter23_judge_frame.json`; yearly return with the size set from each portfolio's own worst fall over all
years, 0.40 / (2 x fall); Sharpe in brackets; the tested coins; the worst fall of every row fell in 2022-2026, so the
judge part's figures equal iteration 22's):
| Weights | All years (2018-2026-08) | Judge part (2022-2026-08) | 2018-2021 | After costs and funding: all years / judge part |
|---|---|---|---|---|
| equal (the present way) | 50.3 % (1.84) | 28.1 % (1.34) | 81.0 % (2.43) | 45.3 % / 26.1 % |
| rank^1 | 62.0 % | 34.4 % | 101.5 % (2.44) | 54.9 % / 31.2 % |
| **rank^2** | **72.8 %** | **41.2 %** | 118.6 % (2.45) | **63.6 % / 36.9 %** |
| rank^3 | 80.9 % (2.05) | 47.3 % (1.65) | 129.9 % (2.44) | 71.3 % / 42.7 % |
| square root of the traded value | 73.1 % (2.07) | 45.1 % (1.65) | 112.7 % (2.49) | 64.5 % / 40.8 % |
| the traded value | 73.0 % (2.03) | 49.6 % (1.67) | 105.0 % (2.39) | 64.3 % / 44.6 % |
| top 3 / 5 / 8, equal within | 94.5 / 82.0 / 64.7 % | 62.5 / 54.7 / 39.4 % | 139.9 / 120.0 / 100.2 % | 82.8 / 72.8 / 56.9 %; 56.0 / 49.9 / 35.4 % |
(Pool 26: the same order; equal 48.1 % / 22.9 %, rank^2 69.3 % / 37.6 %, square root 77.2 % / 46.0 %.)

**Reading.** **By the judge's own test the lean helps: higher on all years and on the judge part, at every setting of
its band (rank^1, ^2, ^3; and the value forms), after costs and after funding.** Before 2022 the Sharpe is level (2.39
to 2.49 against 2.43: the few coins then were mostly the large ones), so the gain is not paid for by the earlier years;
the higher return there comes from the size (each portfolio's own, smaller, worst fall).
**Step back.** The coins measured tonight say: the present list is right as a list, the money spread across it is not;
more money on the largest markets. Before proposing it: the independent check on coins never used (iteration 16),
then the choice of the form (how strong a lean), with its business reason and its risks.

### Iteration 24: is the lean only BTC and ETH? Year by year? A paired luck figure (`iter24_lean_robust.py`)
**Hypothesis (before).** If "the largest markets suit v8" is a gradient of market size, the lean helps among the tested
coins without BTC and ETH too; if it is two coins, it vanishes there. The paired figure: the daily difference between
the lean and equal weights, both at a 20 % fall, resampled by 30-day blocks.
**Expected:** without BTC and ETH, rank^2 still above equal by 3 to 8 points; per year, the lean above in 3 or 4 of 5
years; paired luck <= 5 % with BTC and ETH, larger without them.
**Numbers** (`iter24_lean_robust.json`; judged 2022-01 to 2026-08; Sharpe / at a 20 % fall; the paired difference with
equal weights in points a year at a 20 % fall, its luck by 30-day block bootstrap):
| Lean | Tested 19 | Paired difference (luck) | Tested without BTC, ETH (17) | Paired difference (luck) |
|---|---|---|---|---|
| equal | 1.34 / 28.1 % | | 1.19 / 22.0 % | |
| rank^1 | 1.45 / 34.4 % | +5.2 (1.3 %) | 1.19 / 21.5 % | −0.5 (62 %) |
| rank^2 | 1.56 / 41.2 % | +10.6 (0.6 %) | 1.21 / 21.1 % | −0.9 (65 %) |
| rank^3 | 1.65 / 47.4 % | +15.2 (0.3 %) | 1.24 / 21.3 % | −0.8 (59 %) |
| top 5 | 1.79 / 61.7 % | +25.5 (0.06 %) | 1.26 / 21.5 % | −0.6 (56 %) |
Per year (Sharpe, rank^2 / equal, tested 19): 2022 0.63 / 0.24; 2023 2.65 / 2.74; 2024 2.49 / 2.48; 2025 0.75 / −0.19;
2026 0.38 / 0.09.

**Reading.** Not the expected outcome: **the lean's whole gain is BTC and ETH.** Without them, leaning toward the most
traded of the 17 others does nothing (−0.5 to −0.9 points, luck around 60 %). So iterations 18 to 23 measured one fact
in several forms: **v8 earns persistently more on BTC and ETH than on any other coin** (iteration 1: both above the
median coin in every year from 2019, ETH 2.13 and 2.07 in 2025 and 2026), and "traded value" is the general trait that
happens to single them out (they are the two largest markets by far). With them, the gain is large and beyond luck
(paired 0.6 % for rank^2), in the two bad years above all (2022, 2025).
**Step back.** This changes what can honestly be proposed. A rule "lean on market size" is standard and general, but
its evidence is two coins: the cross-section has no slope beyond them. The business reason must then be about what
makes BTC and ETH different for v8: they are the market's two reference assets (the deepest books, the most
institutional money, futures and funds built on them, the coins other coins follow); a trend in them is the market's
trend; they fell least in 2022 and 2025. That reason predicts the same for no third coin today, so it cannot be checked
on more coins; it can be checked only in time (years after 2026-08) and on the live record.

### Iteration 25: why v8 earns more on BTC and ETH (`iter25_why_btc_eth.py`)
**Question (before).** If the advantage sits in one or two books (for example the hourly ones, which need deep
markets), the reason is the books'; if it is spread, it is the coins'. And on which side?
**Expected:** spread over most books; mostly the long side (v8's long bias on the coins that fell least).
**Numbers** (`iter25_why_btc_eth.json`; before costs, without coin factors; per coin):
| | 2016-2021: BTC+ETH / other tested | From 2022: BTC+ETH / other tested |
|---|---|---|
| Sharpe of the group's average | 2.77 / 1.92 | 1.93 / 1.61 |
| points a year per coin, long side | 32.8 / 9.4 | 14.9 / 12.8 |
| points a year per coin, short side | 2.5 / 0.6 | **6.7 / 1.8** |
| points a year per coin on the days the market fell over 3 % | −20.9 / −7.2 | −16.1 / −14.8 |
| books higher on BTC+ETH (of 14 with both) | 11 | 8 (092-01 4h, 032-01, 001-01, 067-02, 026-03 most) |
**Reading.** Spread over the books, as expected (8 to 11 of 14), so it is the coins, not one book. Not as expected on
the side: before 2022 the long side carried it (BTC and ETH rose most), but **from 2022 the difference is on the short
side** (6.7 against 1.8 points per coin): on the two largest markets v8's shorts earn; on the others they barely do.
A plausible reason, not proven here: on the deepest markets a fall is an orderly trend the signals can follow; on the
smaller coins falls are broken by squeezes. The market's sharp falls cost both groups alike.

### Method check (the designer's note from session 1, 01:13): one scale over the out-of-sample span
Session 1 found that reading each half at its own 20 %-fall scale can reverse a reading. Here: every rule of
iterations 3, 5, 6, 9, 11, 13, 17, 19, 20, 22 is already **walk-forward** (the list or the weights rebuilt at each
window start from the days before it, run on the next window, the coin factors measured again each time) and chained
over the whole judged span (2022-01 to 2026-08), scaled **once** to a 20 % fall on that span, against random draws.
Iteration 23 puts the recommended candidate (the lean) on one scale over 2018-2026 (the size from the all-years fall)
and reads the parts from that one series: the reading holds (higher on all years and on 2022-2026, Sharpe level on
2018-2021). The only readings with a scale per part are iteration 10 (B), by age, and iteration 21 (1), 2018-2021, both
of which concluded "no test possible / no lasting effect"; they do not support any recommendation.
(Housekeeping, 01:33: the 54 fetched price files and the `coverage.yaml` change are hidden from `git status` locally
(`.git/info/exclude`, `git update-index --assume-unchanged`), never committed; both are undone and the files restored
before the last push, as the designer asked.)

### Iteration 14, the reading (records done 01:43; `iter16_outside.json`, v8's 11 daily books, like for like)
**Numbers.** Each outside coin's Sharpe ranked among the 19 tested coins' Sharpes on the same days (percentile, 0.5 =
a typical tested coin); luck = draws of uniform percentiles with a mean at or below:
| Group | From 2022, before costs | From 2022, after measured costs | 2016-2021, before costs | 2016-2021, after costs |
|---|---|---|---|---|
| replay 9 | 0.18 (luck 0.01 %), gap −0.63 Sharpe, 9 of 9 below the tested mean | 0.11 (0 %), gap −0.73 | 0.40 (29 %; 3 coins) | 0.42 (34 %) |
| **illiquid 7** (never used) | **0.33 (5.8 %)**, gap −0.27, 6 of 7 below | **0.23 (1.5 %; 5 with a cost)**, gap −0.44, 5 of 5 below | **0.23 (1.1 %; 6 coins)**, gap −0.97 | 0.19 (0.5 %) |
Per coin from 2022 (before / after costs; tested mean on the same days 0.99 / 0.79): COMP 0.80 / 0.57, ETC 0.85 / 0.59,
OCEAN 1.09 / –, SNX 0.40 / −0.16, STORJ 0.17 / –, XTZ 0.89 / 0.65, YFI 0.82 / 0.13.
Volume (Kraken traded value, 365 days before) against v8's Sharpe across coins: from 2022 +0.41 (p 0.02, 32 coins),
on the 7 unseen alone +0.64 (p 0.12); **before 2022 −0.47 (p 0.03, 22 coins)**.
**Reading.** Outcome (a), milder than the replay coins: **v8 earns less on the 7 illiquid coins, never used by any
step, on both parts** (from 2022 gap −0.27 before costs, −0.44 after, luck 1.5 to 6 %; before 2022 gap −0.97, luck
1 %). So "outside the universe earns less" is not the ranking's selection alone: coins left out of the universe for
liquidity show it too. But **volume is not a stable predictor across coins**: its link with v8's result is positive from
2022 and negative before 2022 (then the most traded were the old coins of the 2017-18 boom and bust). That confirms
iteration 24: the lean's gain is BTC and ETH, not a slope of market size. The 18 venue coins (engine running) will
give the decisive count for the universe boundary.

## Recommendation (provisional, 02:15 UTC; superseded by the final recommendation at the end)
**1. Which coins (the list): the research universe, all of it, nothing outside it, no ranking.** The live bot trades
every coin of `common/coins.md`'s universe (a Kraken USD market, liquid enough, testable on half the check-half windows,
with a perpetual) that has a common record and a measured cost, minus the operator's risk exclusions; the list is
reviewed when the universe is (at each final draw). Today this is the present choice (the 24), plus BAT and MANA once
the 2026-11-28 rule is applied (their records and costs first). *Business reason:* v8's strategies are generic for
mature, liquid markets: inside the universe no trait known in advance separates the coins (iterations 2, 3, 6, 11,
12, 15), so each coin's value is mainly diversification (iteration 5: 0.2 to 0.4 point a year per coin at 19 coins);
outside it, on coins of two different origins, v8 earned less (iterations 7, 14). *Proof against the present choice:*
equal by construction; applied point in time it does not lose (iteration 9). It does **not beat** the present choice:
it states it as a rule.
**2. The ranking: remove it as a chooser of coins** (iteration 13: below random lists of its size in all four
variants; iteration 4: its diversification term rewards the coins v8 earns least on). Keep its measured costs and its
hard filters as readings.
**3. The candidate that beats the present choice (for the judge and the operator, not proven as a coin rule): lean
each coin's money toward the largest markets**, weight = (rank of the coin's Kraken traded value over the 365 days
before each 4-month review)^2, every coin kept. On 2022-2026-08: 41.2 % a year at a 20 % fall against 28.1 % (Sharpe
1.56 against 1.34), after funding 36.9 % against 26.1 %, paired luck 0.6 %; in `change.md`'s frame higher on all years
(72.8 % against 50.3 %) and on the judge part, at every setting of its band (rank^1, ^2, ^3). **Its gain is BTC and ETH
alone** (iteration 24: without them the lean does nothing); the evidence is two coins that have been v8's best every
year since 2019, on both halves (iteration 25), mostly in the bad years (2022, 2025) and, from 2022, on the short side.

### Iteration 16, the reading (records done before 04:10 UTC; read 07:20 UTC, after the session's usage-limit stop)
**State checked at 07:16:** both engine runs finished (11 daily books on the 7 illiquid and on the 18 venue coins),
no process left; the fetched files untouched and uncommitted. The test and its expected outcomes were fixed at 00:45,
before any fetch (above).
**Numbers** (`iter16_outside.json`; v8's 11 daily books, like for like; percentile of each outside coin among the 19
tested coins on its own days, 0.5 = typical; luck = uniform draws with a mean at or below):
| Group | From 2022, before costs | **From 2022, after measured costs** | 2016-2021, before costs | 2016-2021, after costs |
|---|---|---|---|---|
| replay 9 (the ranking's picks) | 0.18 (0.01 %), gap −0.63 | 0.11 (0 %), gap −0.73, 9 of 9 below | 0.40 (29 %, 3 coins) | 0.42 (33 %) |
| illiquid 7 (left out for liquidity) | 0.33 (5.8 %), gap −0.27 | 0.23 (1.8 %), gap −0.44, 5 of 5 below | 0.23 (0.9 %, 6) | 0.19 (0.6 %) |
| **venue 18** (the ranking's later coins; MANA in the universe) | 0.37 (2.5 %), gap −0.19 | **0.26 (0.01 %), gap −0.39, 16 of 18 below** | 0.40 (15 %, 9) | 0.36 (6.8 %) |
| **all 32 to 34 outside coins** | 0.31 (0 %) | **0.22 (0 %)** | 0.35 (1.3 %, 18) | 0.32 (0.4 %, 17) |
Venue coins from 2022 after costs (Sharpe; tested coins on the same days about 0.8): LPT −0.16, APE −0.43, EGLD −0.15,
RUNE 0.14, CVX 0.18, OP 0.31, SAND 0.33, CHZ 0.36, DYDX 0.40, FLOW 0.37, STX 0.62, GALA 0.68, ENS 0.71, QTUM 0.79, MANA
0.71, SUSHI 0.74, JASMY 0.96, IMX 0.85. MANA, the one universe coin of the 18, sits at the tested coins' middle (0.53).
Volume against v8's Sharpe across all coins: from 2022 +0.35 (p 0.02, 46 coins), on the 21 unseen alone +0.27 (p 0.25);
before 2022 −0.24 (p 0.22).
**Reading.** Outcome (b) of the test fixed at 00:45, **not luck**: **on 32 coins outside the research universe, of three
origins, v8 earns less than on the tested coins on the same days**: mean percentile 0.22 after costs (luck under
0.01 %), 30 of 32 below the tested coins' mean; on 2016-2021 too, where they have records (0.32, luck 0.4 %). Part of
the gap is cost (the outside coins cost more: before costs 0.31), most is before costs. Topic 71's "pure luck" is
ruled out; its "wrongly designed" is the ranking's pull toward these coins (iteration 4); its "something else" is the
universe boundary itself: these markets are thinner, younger or less market-led. Within the outside coins, no single
trait (volume, age) ranks them reliably (volume +0.27, p 0.25).

### Session 1's two cautions, applied here
1. **One scale, walk-forward** (01:15): already the form of every rule here (the method check above); the reading holds.
2. **Step 6's "pays alone" is read on 2018-2025 records, so v8's strategies are inflated on those years** (03:18). v8's
   15 strategies are fixed in every test here, so a lift common to every coin list cancels in a difference between
   lists. It would not cancel if v8's strategies were selected for paying on some coins more than others: the research
   draws took 12 of the drawable portfolio coins at every run, so **the tested coins were used to select the strategies
   and the outside coins never were**. The tested-against-outside gap (iterations 7, 14, 16) is therefore exposed to it.
   The evidence that it is not the main cause: (a) topic 71 point 4: the final test's 7 coins, universe coins that no
   research step used, earned per coin and per period like the research coins (before costs from 2022: 1.17 against
   1.07); (b) MANA, a universe coin never drawn, sits at the tested coins' middle; (c) the illiquid coins earned less
   on 2016-2021 too (gap −0.97), and the strategies' selection used both halves alike for all drawn coins; (d) inside
   the tested coins, NEAR and LDO (not drawable on 2026-11-27, so drawn less) are not weaker (NEAR 1.56, LDO 0.57 from
   2022). The BTC and ETH lean (iterations 22 to 25) compares coins that were all drawable and drawn alike; BTC and ETH
   are in the explore half, but so are LTC and ATOM, which are among the weakest. Not measured: a draw-by-draw count of
   how often each coin served a held strategy's selection.

### Iteration 26: the selection coins (session 1's caution at the coin level) (`iter26_selection_coins.py`)
**Found at 07:25 (checked in the records):** 14 of v8's 15 books come from runs on the 6 fixed coins (BTC, ETH, LTC,
XMR, XRP, ZEC; `04_backtest/<run>/backtests/*/run.md`); only `night11_riserun_run` used a draw of 12. So v8's
strategies were selected on BTC, ETH, LTC, XRP (and XMR, ZEC) with their 2018-2025 records: on those coins, 2022-2025
is inside the selection.
**Hypothesis (before).** If selection inflates v8 on its selection coins, they earn more than the other tested coins in
2022-2025 and the gap shrinks in 2026 (after the folds); and BTC, ETH are not special among the selection coins.
**Expected:** (a) inflation: selection 4 above the other 15 in 2022-2025 (luck under 10 %), gap smaller in 2026, LTC
and XRP as high as BTC and ETH; (b) no inflation at the coin level: LTC and XRP at the others' level, BTC and ETH above
in 2026 too.
**Numbers** (`iter26_selection_coins.json`; Sharpe after costs per coin, mean of each group; luck = label permutation
among the 19 tested coins):
| Span | Selection 4 (BTC ETH LTC XRP) | Other 15 tested | Gap (luck) | BTC, ETH | LTC, XRP | ZEC, XMR (selection, data only) |
|---|---|---|---|---|---|---|
| 2022-2025 (inside the selection folds) | 1.20 | 0.93 | +0.28 (14 %) | **1.56** | 0.85 | 0.86 |
| 2026-01 to 08 (after them) | 0.33 | −0.30 | +0.63 (18 %) | **1.34** | −0.68 | 1.63 |
**Reading.** Outcome (b): **no sign that selection inflates v8 coin by coin.** The selection coins other than BTC and
ETH earn like the other tested coins inside the folds (LTC, XRP 0.85, ZEC, XMR 0.86, against 0.93) and below them in
2026 (LTC, XRP −0.68); BTC and ETH stand out both inside the folds (1.56) and after them (1.34 in 2026, 8 months). So
the BTC-ETH fact is not "the coins the strategies were chosen on" (four other coins share that and do not show it); it
holds in the only months after every selection, with the caveat that those are 8 months. The lean's evidence stays
two coins.

### Iteration 17 (prepared at 01:05, run at 07:21): the universe's liquidity rule point in time on every coin with records (`iter17_liquidity_pit.py`)
**Hypothesis (before).** With 32 outside coins earning less (iteration 16), the universe's own liquidity test,
applied at each review with the year before it (100,000 USD a day; band 50,000, 200,000), should pick better coins
than all coins and than random lists, on a pool where most coins were never used; against the present choice: level
(it admits few outside coins).
**Expected:** rule above all coins and random lists (luck <= 5 %), level with the present choice (±2 points).
**Read:** v8's 11 daily books, after measured costs; the coins whose files are Kraken spot (others have no Kraken
volume here); judged 2022-01 to 2026-08.
**Numbers** (`iter17_liquidity_pit.json`; 32 coins with Kraken spot files; Sharpe / at a 20 % fall; the present
choice on this frame (daily books) 1.37 / 30.5 %; all eligible 1.04 / 19.4 %):
| Liquid at least | Coins (outside kept / tested left out) | Rule | Random, median | Luck |
|---|---|---|---|---|
| 50,000 USD a day | 23.9 (7.9 / 3.0) | 1.17 / 27.2 % | 1.04 / 19.0 % | 0 % |
| 100,000 | 22.0 (6.0 / 3.0) | 1.21 / 28.0 % | 1.04 / 18.8 % | 0.3 % |
| 200,000 | 18.5 (3.2 / 3.7) | 1.25 / 27.2 % | 1.02 / 18.7 % | 3.3 % |
**Reading.** As expected against all coins (+8 to 9 points, luck 0 to 3 %): **the liquidity test alone, point in time,
is a real filter on coins mostly never used.** Below the present choice by 2.5 to 3.3 points: it still admits 3 to 8
outside coins (liquid for a year, yet weaker) and leaves out 3 tested coins in 2022-23 (then thinner on Kraken). The
present choice adds what the liquidity test lacks: a long enough tested history (the universe's testability rule).

## Every rule tried (one table; judged 2022-01 to 2026-08, walk-forward, one scale; Sharpe / yearly return at a 20 % fall; the present choice, the 19 tested non-final coins: 1.34 / 28.1 % with window reviews, 1.39 / 29.8 % with yearly reviews, 1.27 / 26.1 % after funding)
| It. | Rule (chosen on data before each review) | Coins | Result | Luck (random lists or weights) | Across its band? | Verdict |
|---|---|---|---|---|---|---|
| 1 | top half by past Sharpe after costs, yearly | 6 to 14 | 1.27 / 26.9 % | 15 % / 18 % | not run | below the present choice |
| 3 | most market-like share (⅔, ½, ⅓), pool 28 or tested, window or yearly | 4 to 19 | 13.5 to 32.8 % | 4 to 95 % | no | none |
| 5 | random lists of k tested coins (reference) | 7 / 11 / 15 / 19 | 23.3 / 26.0 / 27.4 / 28.1 % | | | more coins pay |
| 6 | screens on follow, cost, both (entry and exit, or entry only), p 10 / 25 / 40 | 6 to 21 | 20.4 to 29.0 % (one cell 33.4 %) | 0 to 40 % | no | none |
| 6 | screen on volume (shown only) | 12 to 20 | 26.1 to 28.4 % | 1 to 9 % | level | none |
| 9 | the universe rule point in time (liquid, Y years old) | 6 to 23 | 26.5 to 32.5 % (30.5 % at the coins.md setting) | 1 to 7 % | no (2 years below); carried by 2022 | a setting |
| 10 | traded once Y years old | 10 to 23 | 24.1 to 33.4 % | 2 to 5 % | no | none |
| 11 | tilt on follow; tilt away from costly coins | 19 / 28 | 27.5 to 27.9 %; 21.6 to 26.9 % | 35 to 87 % | flat; loses | none |
| 13 | the ranking (as built or enhanced; pool 28 or inside the tested coins), cut at its score's peak | 5 to 11 | 10.2 to 22.2 % | 61 to 93 % (below chance) | loses | **remove** |
| 17 | the universe's liquidity test alone, point in time, 32 coins (daily books) | 18 to 24 | 27.2 to 28.0 % (present 30.5 % there) | 0 to 3 % | below the present choice | none |
| 18 | a list fixed at 2022-01 (better half by follow, past, cost, volume, calm, age) | 6 | 26.9 to 46.4 % (volume 46.4 %, past 43.7 %) | 3.5 to 41 % | not run | a sign |
| 19 | the most traded share (⅓, ½, ⅔), window or yearly | 3 to 19 | 25.9 to 65.8 % | 0 to 72 % | no (only ⅓) | a setting |
| 20 | the N most traded, N 3 to 14 | 3 to 14 | 62.9 / 42.4 / 61.7 / 46.9 / 39.4 % (N 3, 4, 5, 6, 8); 26 to 28.5 % from 10 | 0 to 3 % (N 3 to 8) | yes for N 3 to 8 | **BTC and ETH** (it. 24) |
| 21 | the same after funding | 3 to 12 | 54.6 % (N 5) against 26.1 % | 0 to 4 % | yes for N 3 to 8 | as above |
| 22 / 23 | lean toward the most traded, every coin kept: rank^1 / ^2 / ^3, square root of value, value | 19 / 26 | 34.4 / 41.2 / 47.4 / 45.1 / 49.6 %; after funding 31.2 to 44.6 %; all years 62.0 to 80.9 % against 50.3 % | 0 to 4 % (paired 0.3 to 1.3 %) | **yes** (judge frame, all years and judge part) | **BTC and ETH alone** (it. 24: without them −0.5 to −0.9 points) |
| 7, 14, 16 | coins outside the universe (not a rule: the boundary's test) | 32 | percentile 0.22 among tested coins after costs | 0 % | both parts | the boundary holds |

## Reading of the night (07:30 UTC)
Outcome (b) of the night's plan for a coin rule in the strict sense, with one candidate of the money's spread that
does beat the present choice. Word by word:
- **which coins:** the research universe. 32 coins outside it, of three origins (the ranking's picks, coins left out
  for liquidity, the venue's other perpetuals), earn less for v8 than the tested coins on the same days, on both parts
  (iterations 7, 14, 16). Inside it, no trait known in advance separates the coins (iterations 2, 3, 6, 10, 11, 12, 15),
  except BTC and ETH.
- **a rule:** every cut, screen and tilt by a trait was tried (the table); none beats the present choice across its
  band, except the lean toward the most traded coins, whose gain is BTC and ETH alone.
- **earns the most / for its risk:** more coins of the universe pay (0.2 to 0.4 point a year per coin at 19,
  iteration 5); outside coins lower the result whatever the screen.
- **after costs:** costs separate coins four times less than v8's results do (iteration 4); leaning away from costly
  coins loses (iteration 11); funding (stage 1) costs the large coins most and changes no ranking of the rules.
- **live:** the 5 final coins of the live list are not read; rounding at the account and live fills are not measured.

## Final recommendation
**1. The list: every coin of the research universe that qualifies, nothing outside it, no ranking, no cut.**
*Rule:* the live bot trades every coin that passes `common/coins.md`'s universe rule (a Kraken USD market; liquid,
100,000 USD a day over 12 months; testable on half the check-half windows; a perpetual on the venue) and has a common
record and a measured cost, minus the operator's risk exclusions; reviewed with the universe, at each final draw.
*Business reason:* v8's strategies are generic for mature, liquid markets: inside the universe the coins are alike for
v8 (three quarters of their spread is luck, iteration 15), so each coin's main value is diversification; outside it,
in thinner, younger or less market-led markets, v8 earns less (32 coins, luck under 0.01 %).
*Proof against the present choice:* it is the present choice stated as a rule (the 24 today; BAT and MANA would join
once the 2026-11-28 rule is applied, with their records and measured costs; MANA earned like a tested coin, BAT less).
It does **not** beat the present choice; it makes it standard and tells future coins where the boundary is.
*Risks:* the universe's liquidity is measured on the 12 months before the draw (in the backtest years, some hindsight:
iteration 17 point in time admits weaker coins); its testability rule makes young coins wait.

**2. The ranking (topic 71): remove it as a chooser of coins; keep its measured costs and its hard filters as
readings.** Point in time its lists earn less than random lists of the same size in all four variants (iteration 13);
its diversification term rewards the coins v8 earns least on (iteration 4: rank against market-following +0.68), its
cost term is too small to matter, and the luck explanation is ruled out (iteration 16).

**3. How many coins:** as many universe coins as qualify (iteration 5: the return at a 20 % fall still rises at 19
coins, by 0.2 to 0.4 point a year per coin); never an outside coin to make up the number.

**4. The candidate that beats the present choice, for the judge (`change.md`) and the operator, as a sizing, not a
coin rule: lean each coin's money toward the largest markets.** Weight = (rank of the coin's Kraken traded value over
the 365 days before each 4-month review)^2, averaging 1, every coin kept (the coin factor times this lean).
*Numbers (19 tested coins, 2022-01 to 2026-08, walk-forward, one scale):* 41.2 % a year at a 20 % fall against 28.1 %
(Sharpe 1.56 against 1.34), worst fall 9.7 % against 12.1 %; after funding 36.9 % against 26.1 %; paired luck 0.6 %;
in the judge's frame higher on all years (72.8 % against 50.3 %) and on the judge part, at every setting of its band
(rank^1: 34.4 %, rank^3: 47.4 %).
*Its evidence is two coins:* without BTC and ETH the lean does nothing (iteration 24). BTC and ETH have been v8's best
coins every year since 2019, inside the strategies' selection folds and after them (2026: 1.34 against −0.30 for the
other tested coins, iteration 26), spread over 8 to 11 of the 14 books, and from 2022 mostly on the short side
(iteration 25). The other selection coins (LTC, XRP, ZEC, XMR) do not show it, so it is not the strategies' selection.
*Business reason (plausible, not proven):* BTC and ETH are the market's two reference assets (the deepest books, the
institutional money and the funds built on them); a trend in them is the market's trend, and their falls are orderly
enough for v8's shorts to follow.
*Risks:* concentration (BTC and ETH from 10 % to about 29 % of the money); a bet that two coins stay special; the trait
was noticed on the judge years; at a small account the least traded coins' money (rank^2 near 0) rounds to 0 units.
*How to confirm before using it:* the judge on the live file (the 24, with the 5 final coins, which this session may
not read); forward, the live record against a paper twin with the lean.

## Untested
- The 5 final coins of the live list (XLM, SOL, UNI, LINK, SHIB): never read; the lean on the 24 (SOL is a large
  market) is unmeasured.
- The 7 illiquid coins on v8's 4 hourly and four-hour books (they have daily files only); the 18 venue coins were run
  on all 15 books (iteration 27: same reading).
- Live costs from the fills since 2026-12-09 (not in the repository); rounding at the live account for a leaned book.
- A draw-by-draw count of how often each coin served a held strategy's selection (iteration 26 compares groups only).
- Volume history on Kraken spot for coins whose files come from Binance or the futures (iteration 17 left them out).
- Years after 2026-08: the only clean test of the BTC-ETH fact in time.

## For the operator's approval (a list; nothing here is changed on the working branch)
1. **Topic 71: remove the ranking as a chooser of coins**; keep `coin_choice`'s measured costs and hard filters as
   readings for the live backtest.
2. **Topic 69 / `live_preparation/coin_choice.md`: write the live list's rule** as recommendation 1 (the universe, all
   of it, minus the risk exclusions, reviewed at each final draw); today's list is unchanged by it.
3. **Apply the 2026-11-28 universe rule at the next portfolio change** (BAT and MANA enter; their common records and
   measured costs first).
4. **The lean toward the largest markets (recommendation 4): run it through the judge (`change.md`) on the live file**
   (the designer's session can read the 24); if it helps there, decide on it knowing its evidence is BTC and ETH.
5. **Record that these coins have now been read with v8's books** (a future final draw must know they are no longer
   unseen for those books): on 2026-12-17, v8's 11 daily books (the 1d books of `combine/portfolios/v8`) on COMP, ETC,
   OCEAN, SNX, STORJ, XTZ, YFI (the windows of `research_2016.json` their data allows, 2017 to 2026-08) and on OP, SAND,
   DYDX, QTUM, JASMY, FLOW, GALA, STX, MANA, CHZ, EGLD, LPT, SUSHI, RUNE, ENS, IMX, APE, CVX (the windows
   their data allows: 9 of them with records before 2022, all from 2022 or 2023 to 2026-08; the 4 hourly and four-hour
   books too, iteration 27, 2026-12-17); the records are in this session's git-ignored folder only, the price files were not kept.
6. **The reasoning layer's "moving on its own" (t −14) is not a coin-choice finding** (iteration 12): if pursued, as a
   coin-day sizing judged by `change.md`, never a strategy change (R4).
7. Topic note: the operator's risk exclusions ZEC and XMR were among v8's best coins (information only; the exclusion
   was decided on risk, whatever the results).

### Iteration 27 (launched 07:25, engine): v8's 4 hourly and four-hour books on the 18 venue coins (`engine_illiquid.py --non-daily`, `iter27_venue_full.py`)
**Step back.** Iterations 14 and 16 compared coins on v8's 11 daily books (75 % of its weight). The untested part: do
the venue coins also earn less on the whole v8 (15 books), whose hourly books (018-05, 026-03, 026-04) and four-hour
book (092-01) are among the strongest?
**Expected (before):** the same reading on all 15 books: the venue coins' mean percentile among the tested coins under
0.35 after costs (luck under 1 %); if the hourly books earn as much on them as on the tested coins, the gap narrows.
**Read:** the 18 venue coins (fetched files, uncommitted), all of v8's books, 2022-01 to 2026-08; the tested 19 on
their common records. Done if the engine finishes before 09:30 UTC; otherwise reported as not done.
**Numbers** (finished 09:14 UTC; `iter27_venue_full.json`; all 15 books on all 18 coins): percentile among the tested
coins on the same days, from 2022: before costs **0.36** (luck 1.4 %), gap −0.20 Sharpe; after measured costs **0.25**
(luck under 0.01 %), gap −0.41, 16 of 18 below the middle (APE, EGLD, LPT at 0; JASMY, IMX 0.58; MANA, the universe
coin, 0.47).
**Reading.** As expected: **the whole of v8 reads as its daily books did** (0.25 against 0.26 on the daily books): the
hourly and four-hour books do not close the gap.

## Working tree restored (09:17 UTC)
The 54 fetched price files of the 18 venue coins deleted, `trading-bot/local_data/coverage.yaml` checked out, the
local hiding (`.git/info/exclude`, `assume-unchanged`) undone: `trading-bot/` is as committed (138 files, no change).
Nothing in `trading-bot/`, `live_preparation/` helpers, `orchestration/combine/` or any card was changed tonight. The
records of v8's books on the 25 coins read tonight stay in this folder's git-ignored `records/` and `records_venue18/`
(this container only); their summaries are the committed `iter14`, `iter16`, `iter17`, `iter27` files.
