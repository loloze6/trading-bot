# Topic 68: the research's direction, and who decides it

Status: open (the operator, 2026-12-07: E29 "to be extended to larger topics on research workflow direction")  
Where: the research loop (`orchestration/research_loop/`), the direction (`common/direction.md`), select_next, the
portfolio's analysis (`orchestration/portfolio_analysis/`)  
Opened: 2026-12-07, from the campaign loop20261206 (stopped by its rule: 4 merges without a portfolio change) and topic 66

## Question
**Does the research look where the portfolio is weak, and are its choices (which box, which idea, when to stop) made by
a mechanical rule or by an agent, on which measure, in line with the objective?**

## What to cover (the operator's list)
1. **A step back on the last nights:** loop20261203b and loop20261206: what each run aimed at, what it found, what entered
   the portfolio, at which cost.
2. **The improvements already made and their impact:** the regime contract and boxes, step 6 on the regime's days, rule
   2 on evidence (topic 63), stable bars (topic 62), the variety runs (topic 61), the direction by the money (A26, A27),
   the stall rule, rule 9: what each changed in the results, measured.
3. **Mechanical or agentic decisions:** which choices are rules today (the target box, select_next's score, the stop
   rule) and which are a model's (ideas, plans, step 7's lines); for each, the measure it rests on and whether that
   measure is the right one.
4. **From the objective and the portfolio's weak points:** the aim (strategies that earn on years the research never
   used, combined to earn more for their risk); v8's weak points measured (e.g. 2022, 2025 and 2026 near Sharpe 0; few
   strategies holding at once, 2 of 15, topic 66; boxes held by a single strategy; short side thin); where the next
   research should look.

## Seen
- loop20261206 (2026-12-06/07, about 93 USD): r02 found 5 real, paying strategies in "rising calm, long", all the same
  bet as 001-01 there (rule 4); r03 none; r04 one, not confirmed on 25 coins; r01 stopped at step 1 (fixed: information
  provided = what a strategy can read).
- Topic 66: a coin holds a position on 95 % of days but usually through 2 of its 15 strategies (weight in use 0.27):
  strategies that act when the others are flat would raise the money at work without diluting a signal.

## First proposal (E29, before the extension)
The loop's target: the coin-days where the portfolio holds little or nothing, not a box a strategy already earns in.

## Questions brought from the next-steps table (2026-12-07)
The operator ("Go for cleaning", 2026-12-07): the research-direction lines of `NEXT_STEPS.md` moved here, to be weighed
in this step back rather than one by one; their full text stays in git (`NEXT_STEPS.md` before 2026-12-07) and in
their run files and topic cards.

| Line | Objective | What it proposed (short) | Status when moved |
|---|---|---|---|
| A5 | The portfolio's risk stays stable whatever the market | Coins grouped by character; weights by risk; money moved by regime | PARKED |
| A6 | Among related strategies in a box, the one kept is chosen by a rule, not by order | The card's rule 4 keeps the strategy already in the box: a rule on which one stays (the best by a fixed measure), or both in parallel at a split weight | PARKED (the operator, 2026-11-26) |
| A7 | A batch research run (the "night") is one standard process, not a set of instructions | A card with its business rules (purpose and expected outcomes written first, sessions, budget, pilot, reading) and one command running every step in order: launch, loop, merge, register, combination, its judge on the unseen coins, the reading; it follows A4's  | PARKED (the operator, 2026-11-26) |
| A24 | Know whether "not confirmed" was "too few cases" | The 49 replayed books that pay and were not confirmed (35 inconclusive, 14 no effect), on the 25 coins: backtest, step 5 by their own measure, step 6; mechanical, 7 sessions (`runs/REPLAY_UNCONFIRMED_COMMON_RUN.md`) | RUNNING |
| B2.2 | A run's first ideas come from the data, not from a theme written closed-book | The first step of a run explores the data in its target box the way line 7.g does, and writes the first ideas | PARKED (weakened) |
| B3 | No money spent finding the same effect twice | Duplicates judged on the plan's config, across a night's sessions | REVIEW |
| B8 | Decide-next as a helper agent, not mechanical: the next idea chosen by why it exists | An agent step reads each idea's reason | PARKED |
| B9 | The market-profile rule checked coin by coin, as step 5 checks a forecast | A verdict on each coin's profile against what its price did next; a per-coin rule or the regime detector only if the verdict shows misreadings | PARKED |
| B21 | Know what our ideas are made of, and how they were reasoned (the operator's two aspects, topic 57) | **A census, no model call:** (1) define an idea's category in `common/` (what it watches, its mechanism, its complexity); (2) by code, which data each of the bot's measures reads, and the tested ideas by what they watch, with the share confirmed; (3) the brief | REVIEW Measured 2026-11-30, second version on standard categories (the operator' |
| B25 | An idea says the recent move it needs, apart from the regime | The business definition of "the idea's situation" (a fall over the last weeks, a nervous month) as part of the idea, built from components by step 3; the regime stays the lasting state | DECIDE |
| B27 | Use the ideas already written, before writing new ones | A backlog run: written, untested ideas taken in `select_next`'s order through steps 3 to 6 only (no step 7: no new idea written), inside a new run (today's data draw of 12 coins and regime), within a budget. Needs a small build: a "no step 7" option, and a way | PARKED |
| C2 | Strategies found after many tries are not luck | A stricter bar for deep strategies; luck by kind of idea | PARKED |
| C3 | Know whether a strategy can earn in choppy markets, before spending there again | Parked, to revisit: [topic 56](56_choppy-markets-why-no-strategy-pays.md) (the observations and options) | PARKED (the operator, 2026-11-27) |
| C4 | The measures everything is judged on mean the same on every run | Three points seen when the formulas were read again (step 6: `06_profitability/helper/check_profitability.py`, `rule.yaml`; step 5: `common/verdicts.md`): (1) Calmar divides by the deepest fall, which grows with the length of the history: the new data use (10. | REVIEW |
| C5 | The plan's test fits the idea, and the same strategy gets the same verdict | Read how each plan words its test (the structure seen: "the move grows with the signal" plus a sub-condition that varies), find the patterns, see which fits which kind of idea, and decide whether step 3 should follow rules drawn from the best structure (the op | PARKED |
| E14 | A measure is built only when its idea will be tested | The components step builds for an idea stopped at step 3 when that idea would be the next one tested, not when it stops | DECIDE |
| E15 | Every card has the standard sections, or says why one does not apply | Decide, card by card, for the sections a card lacks without a stated reason: write the section, or the reason. The six step 7 line cards: "Who judges the output", "To observe"; `07_common`: "Fixed inputs"; `components`: "The fields"; `combine`, `loop`, `run_br | DECIDE |
| E24 | The loop chooses the kind of run by whether a box's money is at turns or not | Use the "regime or strategy" diagnostic (`orchestration/regime_or_strategy/`) at the loop's decision: for a target box whose money left is mostly on labels that held, a run for that market type; mostly on late labels, a run for ideas at the turn | PARKED |

## Status and next
Open: the designer prepares the step back (points 1 to 4, and the questions brought from the table) and a proposal for the operator. New evidence (2026-12-07): v8 is weak in 2025-26 in its final test and on every coin list of the coin-choice replay (`../runs/COIN_CHOICE_REPLAY_RUN.md`): a question of the strategies, not of the coins.

## The step back, by reasoning first (the designer, 2026-12-09; the operator: "a deep logical thinking before and assumptions of explanation", not a brute-force measure)
**Facts (measured, existing files).**
- The portfolio (v21 = v18, 17 strategies) by window against holding the same coins (`orchestration/portfolio_analysis/v21/periods.csv`): in the
  2018 fall (holding -38 % to -54 % a window) it earned +2 % to +4 % a window; in the 2022 fall (holding -27 % to -46 %) about 0;
  in 2025-26 (holding -22 % to -31 % in three windows) -1 % to -4 %. The same kind of market, a different result: what decayed is
  the strategies' edge, not the market type.
- About a third of the portfolio's weight (0.32) is day-of-week effects (weekend, Saturday, Monday, Thursday): the textbook kind of
  effect that fades once a market matures.
- A strategy sees only its own coin (`common/idea_definition.md`: "never alongside another coin, the market or an average of coins";
  `common/data_available.md`: another coin or BTC's trend not provided). loop20261206_r01 stopped on this (cross-asset gaps).
  Night 20261208 r03's theme (the other coins) could only produce own-coin volume and calendar ideas.
- Step 6 asks every strategy alone to beat holding the same coins' Sharpe over 2016-2026 (about 1.06, set by the 2016-17 and 2021
  bull years) and a Calmar of 0.75. Every admission test so far (admission gain, the Sharpe condition, the loop aim) drew from
  candidates that had already passed step 6; their correlation with the portfolio was 0.36 to 0.45.

**Assumptions of explanation (each with what it predicts).**
| # | Assumption | Predicts |
|---|---|---|
| H1 | The effects found are mostly 2016-2021 effects that have faded (crypto matured: futures, ETFs, arbitrage) | the held strategies' Sharpe after 2022 well below before; calendar ones the most |
| H2 | The judge reads 2016-2026 as one block, so an effect strong in 2016-2021 passes even if dead since 2022, and an effect alive only since 2022 (4 years) is "inconclusive" | among recent ideas, many "inconclusive" whose t comes from 2022-2026 alone |
| H3 | "Beat holding alone" removes the strategies the portfolio needs: one that earns when the coins fall is idle or short most days, its Sharpe alone below 1.06 | failed books that earned in 2022 and 2025-26 failed step 6 on "Sharpe minus holding" or Calmar only |
| H4 | The search space (one coin's own price and volume, daily bars) is mined out after about 1,500 ideas; the effects alive in a mature crypto market are relative (coin against coin, coin against the market) or come from other data (funding, basis) that no strategy can read | new ideas land on the held strategies' days (tonight's one admission candidate was a duplicate) |
H1 and H2 explain why the portfolio weakened; H3 and H4 why the search cannot repair it; they hold together, they do not compete.
The admission rules (tested three times) are not the fault: they can only choose among what steps 5 and 6 let through.

**Reviewed with the operator (2026-12-09).**
- *H1 and H2 are one subject* (the operator: "both are about the expiry of an idea"): H1 is the market (an effect dies),
  H2 is our judge (it reads 2016-2026 as one block, so it cannot see the death). Kept as one: **expiry, and a judge blind to it**.
- *H3 was wrong as written:* step 6 already compares a strategy with holding **on the days of the regime it names**
  (`06_profitability/helper/check_profitability.py`), so a strategy that earns in a falling regime is compared with a
  falling market. The operator's point stands instead: the regime can only help if one regime **holds the portfolio's
  drawdown**. Measured already (`portfolio_analysis/v21/analysis.md`, section 4, weak windows by box): in the 8 weak
  windows the coins fell in **every** regime (holding, bps a day: rising agitated -38.8, choppy agitated -35.2, choppy calm
  -26.3, falling calm -19.1, rising calm -15.1, falling agitated -0.9), and the portfolio's loss is spread over every
  box (-0.1 to -5.1 points each). No regime owns the drawdown: the regime is read from the coin's own past at the
  previous close, and in the weak windows it still says "rising" while the coins fall. 41 % of the portfolio's coin-days
  are "regime unknown" (27 %) or "not ready" (14 %).
- *H4 was too quick* (the operator): the variety is measured by the idea category (`common/idea_category.md`, census
  B21 on 1,474 ideas, 393 recorded since): price 98.6 %, own past 100 %; trend, reversal, seasonality only. Never
  tried: derivatives (funding, basis, open interest), order book and trades, on-chain, sentiment, other markets;
  carry, value, volatility, relative value, event. The portfolio's 17 strategies sit in the same corner (own past 17 of
  17; price, volume, calendar only). The operator's check, "test the effect on the portfolio of a new variety of idea",
  matches topic 61's proposed 16-run test (about 480 USD), never run.

**The operator's rule for any fix (2026-12-09):** no hard-coded rule in the engine. An exit when a move is done or given
back (reason 5, topic 35), or a lower exposure in a falling market (reason 10), is a **component of a strategy**, found by
the research, that changes the forecast and so lowers or closes the position, weighted with the other strategies.
**The judge (reason 10):** the measure "what a strategy adds to the portfolio's return at the accepted fall" is step 6's
**Calmar** (yearly return ÷ deepest fall), read on the portfolio with and without the strategy instead of on the strategy
alone (the operator: "isn't it the exact idea reflected by one of the criteria"). Measures launched: reason 5
(`runs/MOVE_KEPT_RUN.md`, branch `measure-move-kept`), reason 6 (`runs/FALLING_POWER_RUN.md`, branch
`measure-falling-power`); the expiry test: `runs/EXPIRY_17_RUN.md` (branch `test-expiry-17`): weakening in falling
markets only (16 of 17, p 0.0003; old coins only 14 of 17, p 0.013), not in rising ones.

**The three measures (2026-12-09, branches `measure-falling-power`, `measure-move-kept`, `measure-worst-falls`; each
card's outcomes committed before its numbers).**
- *Reason 6 (`runs/FALLING_POWER_RUN.md`):* outcome 2, falling-market ideas had a fair trial (falling is 45 % of coin-days;
  median chance 52 % at a typical real effect); from data use 2, 100 of 142 falling verdicts are "no effect": a measured
  absence. Wider: every regime-limited idea has a low chance (rising 32 %, choppy 31 %, against 88 % with no regime).
- *Reason 5 (`runs/MOVE_KEPT_RUN.md`):* mixed; against a random entry (same coin, side, window, bars held), the weakening
  in falling markets is at the entry: from 2022, in down windows, the strategies' best gain is no better than random
  (above it for 16 of 21 strategy-sides before 2022, 10 of 21 from 2022). The exit is not the main fault, except daily
  long trades of 3 bars or more in down windows (best close 5.96 % against 4.69 % random, then -1.04 % kept). No typical
  peak bar: a time horizon would not catch it; a component reading the move given back could.
- *Point 10 (`runs/WORST_FALLS_RUN.md`):* mixed; the fall that sets the size (2025-07 to 2026-05, 17.2 %) is a 10-month bleed
  (12 of 15 strategies lost); two strategies are in the top four losers in 13 and 12 of 13 episodes, each losing about
  twice its share of the positions: 001-01 (high RSI, trend continues) and 018-05 (a plunge in an uptrend rebounds). No
  measured condition (coin regime, market regime, forecast size) sees their losses before; they lose when a rise breaks.
  Leave-one-out: removing 018-05 gives Calmar 2.71 to 3.04 (size 0.94 to 1.05), yearly 46.7 % to 42.7 %.
- *The two recurring losers (`runs/RISE_BREAKS_RUN.md`, branch `measure-rise-breaks`):* mixed, close to "none carries
  over". 9 standard conditions fixed first, chosen on 2016-21, judged on 2022-26. For 001-01, "the coin's fall from its
  20-day high" carries over (-23 then -19 bps a day), but halving the position there changes nothing (Calmar 2.711 to
  2.695, size 0.936 to 0.933): the strategy is already winding down on those days. For 018-05 no condition qualifies; it
  flipped after market sell-offs (after the market's worst 3 days: +66 bps a day before 2022, -15 since). The worst days
  sit where moves are bigger both ways, not where the edge is negative. Next aspect named: the data drawn (funding, open
  interest, liquidations: crowded longs); the local data has funding for 2 coins from 2023-11 only.
- *Protection, not prediction (the operator, 2026-12-09: "lower the position ... protecting against a rise break").*
  Three protections, each a fixed setting applied to every strategy of v8_24coins, simulated on its records (branches
  `protect-keep-gain`, `protect-fast-vol`, `protect-stretch`; cards committed before the numbers). Baseline: Calmar 2.711
  (all years) / 1.521 (2022-26), worst fall at the factors 21.38 %.
  | Protection | Calmar all / 2022-26 | Worst fall at the factors | Outcome |
  |---|---|---|---|
  | Keep the gain (halve after half the best gain is given back) | 2.763 / 1.600 | 20.54 % | protects, modestly |
  | Faster volatility (10-day against 60-day) | 2.31 / 1.23 | 23.4 % | does not |
  | Stretched rise (halve beyond 2 standard deviations) | 2.460 / 1.264 | 22.30 % | does not |
  Readings: the sizing brings the portfolio back to one reference swing before the fall is measured, so a protection
  helps only if it cuts the fall **per unit of swing**. The fast crashes (2 to 7 days) are cut 25 to 45 % by the faster
  volatility, but the fall that sets the size is the slow 10-month bleed (2025-07 to 2026-05), which no swing or stretch
  measure sees. Note: the "return at the accepted fall" is computed in two frames across the sessions (fast-vol recomputes
  the coin factors: baseline 42.7 %; the other two: 46.7 %); Calmar and the worst fall at the factors compare.
- *Own-results protection (2026-12-09, branches `protect-own-results-strategy`, `protect-own-results-coin`):* halve while
  the last 60 days are in loss.
  | Version | Calmar all / 2022-26 | Worst fall at the factors (size) | Yearly at the accepted fall, all / 2022-26 |
  |---|---|---|---|
  | none | 2.711 / 1.521 | 21.38 % (0.936) | 46.7 / 26.2 % |
  | per strategy, 60 d | **3.123 / 1.753** | **17.03 % (1.174)** | **52.2 / 29.0 %** |
  | per strategy, 30 d (sensitivity) | 2.397 / 1.349 | 20.36 % (0.982) | 39.5 / 22.3 % |
  | per strategy and coin, 60 d | 2.486 / 1.291 | 20.67 % (0.968) | 38.5 / 20.1 % |
  | keep the gain + per strategy 60 d | 3.098 / 1.778 | 16.43 % (1.217) | 51.8 / 29.1 % |
  Per strategy at 60 days is the strongest protection tested (the bleed 17.24 % to 13.01 %), but 30 days fails: the result
  depends on the window, so it may be a fit. Per coin fails (a 60-day sum on one coin is noise: halved days still pay).
  Keep the gain adds nothing on top. Next proposed: the same rule over windows fixed in advance (30, 45, 60, 90, 120,
  180 days) read as a curve, not to choose one: a broad band of long windows that help = a horizon; 60 alone = a fit.
