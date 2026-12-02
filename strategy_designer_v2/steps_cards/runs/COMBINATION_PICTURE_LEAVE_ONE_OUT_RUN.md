# COMBINATION_PICTURE_LEAVE_ONE_OUT (2026-12-02): is each strategy useful to the portfolio, whatever it looks like alone? (written before the measure)

**The operator (2026-12-02):** "is a strategy useful to the portfolio, whatever it looks like alone? Settle 'useful
alone or useful together' with one number per strategy." No model call, no backtest: finished records read in memory
with the workflow's own functions (`orchestration/combine/helper/update.py`, `combine.py`, `addition.py`,
`orchestration/portfolio_analysis/helper/analyse_portfolio.py`), as `portfolio_rules_quick/rules.py` does. Nothing
written in `orchestration/combine/portfolios/` or `orchestration/portfolio_analysis/`; the workflow's code and cards
untouched. Files: `topics/57_review/combination_picture/leave_one_out/`. Two other sessions work on the same
candidates (portfolio variants; crowding per box): not done here.

## Purpose
One question: **for each strategy of the portfolio, does the portfolio do better with it than without it, at equal
risk, and does that answer match "confirmed and paying alone"?**

Why: step 2 of the combination admits a strategy by its own answers (step 5 confirmed, step 6 profitable enough);
v7 holds 19 strategies of 122 candidates. Whether each of them earns its place has never been measured. The operator's
point: since step 6 scores a strategy on its regime's days, "weak alone, useful together" should be rare.

## The words (defined before any number)
- **The two portfolios.** **v7**: `orchestration/combine/portfolios/v7/portfolio.json` (19 strategies, 122
  candidates), its weights as stored. **The strict one**: the same 122 candidates, kept only when their **common
  record** (`orchestration/common_record/<run>/<id>.json`) says step 5 **confirmed** and step 6 **profitable enough**
  (84 of 122), then rules 1 to 5 (`update.select`, rule 4 at the card's 0.6 on the days of the shared boxes).
- **(a) Removed alone:** the portfolio without the strategy, every other strategy at its weight unchanged (the money
  it had is left in cash). It answers: what does this strategy add to *this* portfolio?
- **(b) Removed and the rules rerun:** rules 1 to 5 on the candidates without it; another strategy may enter in its
  place (a strategy it had kept out by rule 4) and the weights may change. It answers: what would the *rules* give
  if this strategy did not exist? The strategies that enter or leave are named.
- **The measures** (`update.measure`, calendar days, the 25 portfolio coins, as v7's `measures.json`): Sharpe, worst
  fall, and the **yearly return at a 20 % worst fall** (every daily return multiplied by one scale so that the worst
  fall is 20 %; `update.at_fall`): the comparison at equal risk, because removing a strategy with its money left in
  cash lowers the risk by itself.
- **The one number per strategy: its usefulness** = the portfolio's yearly return at a 20 % worst fall **with** it
  minus **without** it, in (a). Positive: the portfolio is better with it.
- **Windows** (`common/period.md`): the 32 windows of `research_2016.json`, named w1 to w32 with their year. A window
  is **weak** by the analysis's rule (`analyse_portfolio.periods`: step 6's Sharpe or Calmar bar failed in the
  window). A **falling-market window**: holding the coins (equal weight, v7's coin-days) returns below -10 % in it,
  fixed once from v7's `periods.csv` (14 windows: w7 w8 w9 w12 w17 w18 w19 w20 w21 w23 w26 w28 w30 w31), the same
  set for every comparison.
- **Better with than without in a window:** the window's return of each portfolio at its own whole-period 20 %-fall
  scale (equal risk; `addition.measures`), with larger than without.
- **The noise bar, fixed now:** if a strategy changed nothing, "better with" would be a coin toss in each window:
  16 of 32 on average (± 2.8). **22 or more of 32** happens by chance less than 2.5 % of the time (binomial, one
  side); so does **10 or fewer**. Hence, for each strategy:
  - **helps**: better with in 22 or more windows;
  - **hurts**: better with in 10 or fewer;
  - **neutral**: 11 to 21 (the sign of its usefulness is shown, not read as a finding).
  A rough bar: windows are not independent draws, and 19 + n strategies are tested at once (about one in 20 crosses
  a 2.5 % bar by chance).
- **Alone** (its common record, the same one the portfolio uses): step 5's status, step 6's status, Sharpe and Calmar
  (step 6's measures), its **regime** (the regime its plan names, `Regime:` line; "none" for an idea naming no market),
  its side (the register's), its weight in the portfolio. **Paying alone** = step 5 confirmed and step 6 profitable
  enough.

Why this cannot leak: finished records read after the fact; the rules that build each portfolio read no result beyond
step 6's answer and the sign of a book's return in its boxes; the falling-window set is read from holding, not from
any strategy.

## Method
1. Rebuild v7 in memory by `update.select` on its 122 candidates; it must give v7's 19 strategies and weights, and
   `update.measure` v7's Sharpe 2.068 and +60.8 % at a 20 % fall (proof that the in-memory reading is the workflow's).
2. Build the strict portfolio by the same call on the 84.
3. For each strategy of each portfolio: (a) and (b), each measured; by window; weak windows; falling windows.
4. Tables; then the step back. Correlations of rule 4 cached in memory (the same function, read once per pair).

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| X1 | Most strategies (15 or more of 19 in v7) are **neutral** by the window count, whatever their usefulness | the helps / neutral / hurts counts | removing one strategy of weight 0.08 to 0.33 moves the portfolio less than the noise: a single strategy's place cannot be judged this way; only the large-weight ones can |
| X2 | A few (1 to 4) **help** clearly, mostly the largest weights or the only short strategies (falling calm short) | usefulness and window count of each | the portfolio rests on a few strategies; their loss is the risk to watch |
| X3 | One or two **hurt** | count of 10 or fewer windows, usefulness below 0 | a rule admits a strategy that costs the portfolio; which rule (2: return in its boxes above 0; 4: correlation) is to be read |
| X4 | In v7, the strategies **not paying alone** (by their common record) are mostly neutral or helping, not hurting; "weak alone, useful together" happens in 0 to 3 cases | the cross table alone x together | the operator's point holds: step 6 on the regime's days lets few useful strategies out (or in) wrongly |
| X5 | "Weak alone, useful together" is frequent (4 or more strategies not paying alone that help) | the same table | step 6's answer is a poor filter for the portfolio; admission by contribution would be a topic for the operator |
| X6 | (b) differs little from (a) for most strategies: a removed strategy's place is taken by a close relative | the strategies entering in (b) and the gap between (a) and (b) | the portfolio's quality is in the rules and the pool, not in any one strategy |
| X7 | The strict portfolio is about as good as v7 (within 5 points at a 20 % fall) | its measures beside v7's | the strategies not paying alone carry little |

## During the run
- First launch stopped on a path error, the second on a JSON key type (numpy integer) after v7's measures: fixed in
  the script, rerun from the start. No change of method.
- Proof (method step 1): v7 rebuilt in memory by `update.select` equals its stored 19 strategies and weights; its
  measures equal `measures.json` (Sharpe 2.068, +60.8 % at a 20 % fall) and its weak windows equal
  `portfolio_analysis/v7/periods.csv` (w12 w18 w21 w28 w30 w31 w32).

## Reading
(2026-12-02, about 11:30 Paris; `topics/57_review/combination_picture/leave_one_out/results.md`, every strategy with
its full name; `results.json`.)

**Outcomes: X1 did not happen; X2 partly; X3 yes (4 in v7, 0 in strict); X4 yes, at its upper edge (3); X5 no; X6
no; X7 no: the strict one is better at equal risk.**

**The two portfolios:**
| | v7 | strict |
|---|---|---|
| Candidates; strategies | 122; 19 | 84; 9 |
| Sharpe | 2.07 | 2.09 |
| Worst fall | 7.2 % | 8.6 % |
| Yearly at a 20 % fall | +60.8 % | +73.5 % |
| Weak windows | 7 | 9 |
| Mean falling-window return, at equal risk | +3.6 % | +1.5 % |

**Removed alone (a), by the bar fixed before (22 / 10 of 32 windows):**
| | helps | neutral | hurts |
|---|---|---|---|
| v7, paying alone (7) | 2 | 4 | 1 |
| v7, not paying alone (12) | 3 | 6 | 3 |
| strict (9, all paying alone) | 4 | 5 | 0 |
By chance, about 1 of 28 tests would cross each bar; 9 cross the "helps" bar and 4 the "hurts" bar: most of these
are larger than the noise.

**v7, the strategies that cross a bar** (usefulness = yearly at a 20 % fall, with minus without; windows better with):
| Strategy (short) | Weight | Alone: step 5 / step 6; Sharpe; Calmar | Usefulness | Windows | Verdict |
|---|---|---|---|---|---|
| night11_riserun 092-01 long-run-pause-continues | 0.077 | confirmed / profitable; 1.45; 1.21 | +6.4 | 29 | helps |
| night7c_chopreversal 032-01 calm-chop-continuation-lean | 0.077 | confirmed / profitable; 1.09; 0.84 | +7.1 | 22 | helps |
| brief_absorption 030-03 heavy-volume-bottom-close-rebound | 0.077 | confirmed / **not** profitable; 0.85; 0.79 | +3.8 | 26 | helps |
| retest_weekend 026-03 saturday-continuation-with-weekly-trend | 0.077 | confirmed / **not** profitable; 1.03; 0.70 | +2.0 | 27 | helps |
| retest_monday 011-01 weekend-reversal-in-rising-volatility | 0.077 | confirmed / **not** profitable; 0.38; 0.10 | -0.0 | 22 | helps (by windows only) |
| night4_volumehour 028-04 quiet-dip-in-uptrend-recovers | 0.077 | confirmed / not profitable; 0.49; 0.12 | -5.4 | 4 | hurts |
| night9_fallcalmfade 074-01 run-break-fade-steep-slide (short) | 0.167 | confirmed / not profitable; 0.42; 0.15 | -4.5 | 9 | hurts |
| replay_night9_chopmonth 067-02 calm-choppy-month-rise-continues | 0.083 | confirmed / **profitable**; 1.05; 1.63 | -2.4 | 9 | hurts |
| replay_night8_choppycalm 058-02 agitated-falling-selloffs-rebound | 0.111 | no effect / not profitable; 0.28; 0.10 | -2.0 | 7 | hurts |
The largest weight, replay_night9_fallcalmwide 077-01 wide-low-close-rebound (0.333, inconclusive alone), is neutral
(+0.3, 13 windows).

**Where alone and together disagree (the operator's question):**
- **Weak alone, useful together: 3 of 12 non-paying strategies in v7**, two of them clearly (brief_absorption 030-03,
  +3.8, 26 windows; retest_weekend 026-03, +2.0, 27 windows), both near step 6's bars (030-03 passes Sharpe and Calmar, 0.85 and 0.79, and fails only "Sharpe minus
  holding's", -0.23; 026-03 fails Calmar, 0.70 against 0.75); the third (retest_monday 011-01, Sharpe 0.38) helps in 22 windows but adds nothing at equal risk (-0.0). So
  "weak alone, useful together" is **rare and marginal**: no strategy far below step 6's bars helps.
- **Paying alone, hurts together: 1** (replay_night9_chopmonth 067-02, -2.4, better in only 9 windows; in the strict
  portfolio it is neutral, +0.1).
- **Not paying alone and hurting: 3 of the 4 hurting strategies** (028-04, 074-01, 058-02). The strict admission
  removes all three.
- The strategy's own Sharpe ranks its usefulness fairly well in v7 (rank correlation +0.63, 19 strategies), not at
  all among paying ones (strict: +0.18, 9): step 6 separates useful from harmful; above its bars, the figures alone
  do not say which strategy helps most.
- The one number and the window count can disagree: paying_rerun 001-01 (Sharpe 1.72, the best alone) has +4.1 in v7
  and +4.3 in strict, but is better in only 14 to 15 windows: its gain sits in a few windows, and it costs the
  falling-market windows (-2.0 to -2.5 points), as does paying_rerun 018-05.

**Falling markets:** the one strategy that earns there in v7 (074-01, short: +1.2 points in falling windows) costs
the whole period (-4.5). The strict portfolio has no short-only strategy: weaker in falling windows (+1.5 % against
+3.6 %), 2 more weak windows, better overall.

**(b), the rules rerun without it: unstable.** In v7, removing one strategy and rerunning the rules reweights 16 to 18
of the 18 others (rule 5's crowding and rule 4's order) and moves the result by up to 12 points: without night6_yearlow
031-01 volatile-down-day-next-day-rebound (neutral in (a), -0.7), the rebuilt portfolio is 12.3 points worse at equal
risk and worse in 31 of 32 windows (night6_longreversal 031-03 enters, replay_night8_choppycalm 058-02 leaves). (a) and
(b) have opposite signs for 7 of 19 strategies in v7, 3 of 9 in strict. Twice a removed strategy is replaced by a
sibling of the same idea (077-01, 001-01), and the sibling does worse.

## Step back
- **The operator's question, settled by one number:** in v7, 5 strategies help, 10 are neutral, 4 hurt; "weak alone,
  useful together" is rare (2 clear cases, both just under step 6's bars) and "paying alone, harmful together" happens
  once. Step 6's answer on the common record is a good filter: 3 of 4 harmful strategies fail it.
- **The one change a practitioner would make:** admit by the common record's answers (step 5 confirmed and step 6
  profitable enough on the 25 coins), the strict portfolio: no harmful strategy left, +12.7 points at equal risk,
  half the strategies. Its cost: no working short, weaker in falling markets (+1.5 % against +3.6 % a falling window).
  It is the "admission by the 25-coin answers" parked on 2026-12-01; the decision is the operator's (a rule change,
  on results read here, so to be confirmed on the unseen coins like rule 4's 0.6).
- **A second finding, larger than most single strategies:** the rules' result depends on which strategies happen to
  be in the pool (b): one removal reshuffles almost every weight and can move the result by 12 points. The order of
  rule 4 (first made enters, its relatives are out) decides which sibling stands for an idea, and the first is not
  always the better. To be read with the session on portfolio variants, not decided here.

## Untested
- Any finer test of noise than the window count (e.g. a block bootstrap of the daily returns); windows are not
  independent and 28 strategies were tested at once.
- The unseen coins and the final coins (never used here).
- Removing strategies in pairs (the two weekend shorts 026-03 / 026-04; the night6_yearlow family).
- A falling-window set of another threshold than -10 %; costs of the leverage in the 20 %-fall scale.
