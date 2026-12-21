# Distinct bets: a bet, the same bet, a set of distinct bets, the largest set, a share of the portfolio's risk

(Shared definition, `../HOW_WE_DESIGN_A_CARD.md`; a definitions card: no input, output or model sections, so the card's
shape is the words, each with its business definition, its reason, one real example and how it is read. Written
2026-12-18 (night of 2026-12-18, session A, `../runs/NIGHT_20261218_PORTFOLIO_RULE_RUN.md`), before any code of the new
rule. Asked by the operator, 2026-12-17: ""keep the largest set of really different bets" ok if we define properly and
cleany the terms "set" and "bets" meaning busines definition and card." The designer's draft was the starting point;
where this card departs from it, it says so and why. Examples: `../runs/night_20261218/portfolio_rule/definitions_examples.py`
and `definitions_examples2.py`, their `.json`; the common records of the 25 portfolio coins, all 32 windows, the
register's kinds, unless said.)

## Business objective, one question
**When the portfolio holds two strategies, does it hold two sources of return or the same one twice, and which group
of strategies holds the most sources at once?**
Why: a portfolio's return at the accepted fall grows with the number of independent sources of return it holds, not
with the number of strategies (two copies of one source fall together). Night of 2026-12-17 (session 1): a portfolio
holding as many distinct bets as possible beat the rules then in force ("brief_order", in force until 2026-12-20, which keep whichever version of a bet was found first)
on years not used to choose, and the gain disappeared when near-copies were counted as distinct (rule 4's bar loosened
to 0.7) or when "the same" was read on all days (a plain correlation).

## The words

### A bet
**What a strategy stakes money on: a situation in a coin's bars and the move it expects after it, as it shows in the
days it gains and loses.** The idea names the situation and the move; **the bet is read from what the strategy earns,
not from its idea's words.**
- *Why the departure from the draft* (which stopped at the idea's words): two ideas written differently can catch the
  same move. Example: `035-02_swing-wide-low-close-rebounds` ("a wide swing that closes low rebounds") and
  `036-01.g1.b1_scaled-fall-rebound-more-coins` ("a fall scaled by the coin's swing rebounds"): different words, and on
  the 1,191 days of their shared box (falling agitated, long) their daily returns correlate at **0.87**: one bet.
- *Example:* `074-01.b1.d2_run-break-fade-steep-slide` (night9_fallcalmfade_run), its plan: "in a falling market, the
  first up day after a run of consecutive down days" (the situation), "the coin's close falls over the next day" (the
  move: a short held one day). It trades in three boxes: choppy agitated short, falling calm short, falling agitated
  short. It is one of v24's 18 strategies (weight 0.2).
- *Not the same word as* `common/bets.py`'s "a bet": there it is one occasion where a strategy places its bet (one
  entry, the holding period's rule). One strategy, one bet, many occasions. (The clean-up may rename `bets.py`'s word
  "an entry"; not done here.)

### The same bet
**Two strategies are the same bet when, on the days of the boxes they share, their daily returns move together, or
exactly against each other, closely: the correlation in size at or above 0.6, on at least 365 such days.**
This is rule 4's existing test (`orchestration/combine/card.md`, rule 4; `combine.shared_days_correlation`), named.
- **The days of the boxes they share** (`regime.md`, "the days of a shared box"): for each strategy, its coin-days whose
  coin is, at the day's close, in the regime of a box both are placed in; its daily return there is the mean over
  those coins. **Why those days, not all days:** two strategies compete only where both trade; on the days either is
  flat its return is 0, and those days dilute the correlation, so a strategy that trades rarely looks unlike
  everything. Measured (all 202 strategies admitted on 2026-12-18, the register's kinds): of the **6,059 pairs** that are the
  same bet on the days of their shared boxes, **1,988 (33 %)** have a correlation under 0.6 over all calendar days. The
  pair above: 0.87 on its shared box's days, **0.27 over all days**. Session 1 (iteration 25): with a plain correlation
  the largest set holds near-copies (41 strategies against 37) and loses the whole gain (+49.2 % against +65.9 % a year
  at a 20 % fall; with the step-6 lookahead, both).
- **0.6** (rule 4's bar, provisional since 2026-12-01; 0.5 the card's fallback): one explains at least 36 % of the
  other's daily moves. Under the largest-set rule the bar **must not be loosened**: at 0.7 the gain disappears (session
  1, iteration 23), at 0.5 it holds (iterations 23, 39).
- **In size** (the correlation's absolute value): a strategy and its near-mirror (correlation -0.9) are one bet taken
  both ways; holding both cancels out, it does not add a source.
- **365 days:** under a year of shared days, two strategies are not comparable, and are not called the same bet.
- *Example, not the same bet:* `022-01...b1_rebound-after-large-daily-falls` and `058-03.b1_calm-rise-continuation-all-coins`
  share the box rising calm long: 0.30 on its 1,434 days.
- *Two strategies that share no box* never compete for a box's place and are not compared: not the same bet.

### A set of distinct bets
**A group of admitted strategies, at one date (a version, built on the records known then), in which no two are the
same bet.** "Admitted" is the portfolio's rule 2 in force (since 2026-12-20, distinct_bets's: step 5 confirmed on its
own run and on the portfolio coins, step 6 profitable enough or failed on its Calmar alone (its other checks still
asked), not shown to lose in a box; brief_order's, until then: the same with step 6 profitable enough).
- *Example:* v24's 18 strategies: of their 153 pairs, 101 share a box on at least 365 days; the largest correlation
  among them is 0.595 (under 0.6), the mean 0.21. A set of distinct bets.

### The largest set
**Among the admitted strategies, the set of distinct bets with the most strategies. If several sets have that size,
the one whose strategies move together least: the lowest sum, over its pairs that share a box (365 days or more), of
their correlation in size on the days of the shared boxes** (pairs that share no box add 0: they never compete). If
still equal, the first by key. It reads no return, no Sharpe, no verdict: only which strategies are the same bet and
how closely the others move together; it does not depend on the order the strategies were found in.
- *Why the most:* each distinct bet is a separate source of return; at the same accepted fall, more independent
  sources give a higher return (the diversification argument; Grinold's law: the return per unit of risk grows with
  the square root of the independent bets). Session 1 (iteration 17): brief_order's 18 hold about 10.5 independent bets, the
  largest set's 34 about 13.3.
- *Why "move together least" to break a tie:* among sets of the same size, the one whose bets are the most really
  different. It is the designer's draft, made exact. **It departs from session 1's tie-break** (the lowest sum of
  correlations of each held strategy with the strategies it is related to), which had no business reason of its own
  (it came from a heuristic's order). Measured on 2026-12-18: both reach 34 strategies; they share 25; the sum over the held
  pairs is 86.8 (this card's) against 91.3 (session 1's).
- *How it is found:* an exact integer program (`scipy.optimize.milp`): first the largest size, no two held strategies
  the same bet (the maximum independent set of the "same bet" graph, a standard problem); then, at that size, the
  least sum. The 202 admitted strategies of 2026-12-18: 34 held, solved to optimality in 33 seconds. The solver has
  a 15-minute limit; a set not solved to optimality within it is said in the version's `left_out` (`combine.largest_set`).
- *Example:* built on 2026-12-18 on all windows (paying + Calmar-only, register kinds), 202 admitted, 6,059 same-bet
  pairs: the largest set holds **34** strategies; brief_order's rules hold 18. (v27, 2026-12-21, by the set in force:
  290 candidates, 37 held.)
- *brief_order's rule 4 (in force until 2026-12-20) against this definition:* brief order also yields a set of distinct bets (no two the same bet),
  but not the largest: it keeps whichever version of a bet was found first, which can block two other bets.

### A share of the portfolio's risk
**The part of the portfolio's daily ups and downs (its variance) that comes from one strategy: its weight times how its
daily return moves with the portfolio's (the covariance), divided by the portfolio's variance.** The shares add up to
1; a strategy that offsets the others (a hedge) can have a share near 0 or below.
**Equal risk contribution** (distinct_bets's weights, in force since 2026-12-20): the weights at which every held strategy carries the same share,
1 ÷ the number held. Standard: Maillard, Roncalli and Teiletche (2010); solved by Spinu's convex form, one solution
whenever the covariance is positive definite.
- *Read on:* each held strategy's daily return on its own (rule 6 on it alone: the mean over its coins of the day, 0 on
  a day it holds nothing), on the windows known when the version is built (the years before; no later day). The sum of
  the weighted series is close to, not exactly, the portfolio's (rule 6 averages over every coin of the day; session 1,
  iteration 17).
- *Why the variance, not the worst fall:* the fall is one event, read once per history; a share of it cannot be
  estimated per strategy (tail parity was ill-posed when a member hedges: session 1, iteration 4). The variance is read
  on every day, and a strategy's risk carries from one period to the next while its return does not
  (`../runs/STRATEGY_TRAITS_RUN.md`: exposure 0.97, share of the falls 0.84; 2026-12-04: a result on one half says nothing
  of the other).
- *Why equal shares:* once the admission cannot see the years judged, the members' returns cannot be estimated; the
  standard allocation is then by risk alone: no member, by moving more, decides the portfolio's fate, and a member that
  diversifies the others gets more money. No return is read.
- *Example* (the largest set built on 2026-12-18, 34 strategies, covariance on all 32 windows): with rule 5's weights the risk
  shares run from **9.4 %** (`022-02...b1_28-day-m...`, weight 2.4 %) down to about **0 %**; with equal risk
  contribution each carries **2.9 %**, by moving money: `077-01.b1` 13 %, `074-01.b1.d2` (short) 10.5 %, `026-04`'s
  Calmar-only version 8.4 %, `022-02` 0.6 %.
- *brief_order's rule 5 (in force until 2026-12-20) against this definition:* rule 5 shares money by crowding (1 ÷ the strategies in its most crowded
  box), not by risk; its risk shares are unequal.

## Why none of this can leak
Every word is read at a version's date on the records known then: the boxes and their days (each day's regime uses
closes up to that day), the correlations and the covariance on the windows before the version. No word reads a return's
level, a Sharpe or a verdict; the verdicts that decide admission are rule 2's, named there.

## What this card does not define
Which strategies are admitted (rule 2, the combine card); the boxes (`regime.md`); the measure of a portfolio (the
return at the accepted fall, `orchestration/combine/card.md`); how a rule is judged (the honest judge's card).
