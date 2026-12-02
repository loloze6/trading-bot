# Combination picture, crowding (2026-12-02): in a box, do more strategies active at once earn more, the same, or less per strategy? (written before the measure)

**The operator (2026-12-02):** "per regime box, is there a pattern between the number of strategies active at the
same time and the profitability in that box?" Asked of this session by the designer (session
`session_012maTgWM76oDznqZN8sKFQE`). No model call, no backtest: a picture, read from finished records. The workflow's
code and cards are not changed. Files: `topics/57_review/combination_picture/crowding/`.

## Purpose
One question: **when several strategies hold a position in the same box on the same coin and day, is each one's
profit the same as when it is alone (independent bets: more strategies help), higher (they confirm each other), or
lower (crowding: the same bet repeated)?**

Why: the combination's rule 4 keeps out a strategy too correlated with one already in on the days of their shared
boxes (0.6, provisional), and rule 5 runs each strategy at 1 ÷ the number in its most crowded box
(`orchestration/combine/card.md`). Both assume that strategies crowding one box are partly one bet. Nobody has measured
whether profit per strategy changes with how many are active together. v7 holds 19 of 122 candidates; its boxes hold
from 1 ("falling agitated short") to 13 ("falling calm long") strategies (`portfolios/v7/portfolio.json`, `box_counts`).

## The words (business first)
- **A coin-day:** one coin, one day, read at the day's close (hourly and 4-hour books too: the day's last bar).
- **A box:** the coin's regime that day (`common/regime.md`, read by the one reader `boxes.day_regimes`) and a side
  (long, short): twelve boxes. A coin-day whose regime is unknown is in no box and is left out.
- **Active:** a strategy is active on a coin-day when it holds a position at that day's close; its box is the coin's
  regime that day and its position's side.
- **Its return that coin-day:** what that position earns, from that close to the next close, in the same window
  (`boxes.read_book`'s convention: the position held at a close earns the next day's return).
- **n:** on a coin-day, the number of candidates active in one box. Buckets: 1, 2, 3, 4-5, 6-9, 10+.
- **The combination's return:** the equal-weight mean of the active strategies' returns that coin-day in that box.
- **Agreement:** on a coin-day, strategies active on the same side of the coin agree; strategies on opposite sides
  disagree.
- **Crowding as similarity:** for two strategies, the correlation of their returns on the coin-days both are active
  in the same box (at least 30 such coin-days, else unknown); on a coin-day, the mean of that correlation over the pairs
  of active strategies whose correlation is known.
- **A standard error by day:** coins move together on a day, so coin-days of one day are not independent bets. The
  coin-days of a cell are first averaged per day; the standard error is the spread of those daily means ÷ √(days).

## Method (every choice fixed before any number is read)
- **Strategies:** the 122 `candidates` of v7 (`orchestration/combine/portfolios/v7/portfolio.json`), each on its
  common record (`04_backtest/<run>/common/backtests/<id>/`: the 25 portfolio coins, the 32 windows of
  `research_2016.json`; never the final coins). Each marked **confirmed and paying** when its
  `orchestration/common_record/<run>/<id>.json` says step 5 "confirmed" and step 6 "profitable enough". Every table is
  also given restricted to v7's 19 strategies.
- **Reading a record:** `lib.coin_days`, `boxes.day_regimes` (the regime), the return as above; a coin-day held twice
  (overlapping windows) is kept once (the first window, as `combine.coin_day_regimes` does).
- **Measure 1, n and profit, box by box:** for each box and n bucket: coin-days, days, mean return per active
  strategy (over strategy-coin-days), mean of the combination (over coin-days), share of coin-days with a positive
  combination, the standard error by day of the combination. Also **the return per strategy above its own mean in
  the box** (each strategy's return minus that strategy's mean over all its coin-days in that box), so that a pattern
  is not only "different strategies are active at high n".
- **Measure 2, agreement:** each active strategy-coin-day classed by the coin-day's whole set of active candidates
  (every box of that coin and day): **alone** (the only one), **agreeing** (2 or more, all on its side),
  **disagreeing** (at least one on the other side). Return per strategy, by its side; agreeing also by how many agree.
- **Measure 3, similarity:** per box, coin-days with n ≥ 2 classed by their mean pair correlation (under 0.2, 0.2 to
  0.4, 0.4 to 0.6, 0.6 and over): return per strategy and above its own mean. The correlation is read on the same
  coin-days whose returns are compared (in-sample by construction; said in the reading).
- **Measure 4, control, the market:** per n bucket, the coin's own move over the day the positions earn (close to
  next close, from `trading-bot/local_data/kraken_<COIN>_1d.csv`): its mean size |r|, its mean r. Then measure 1's
  return per strategy above its own mean, by n, within thirds of the coin's move size (quiet, middle, strong; thirds
  of all coin-days in a box), so that a pattern is not "more strategies are active when the coin moves a lot".
- Why this cannot leak: it reads finished records after the fact for a picture; no rule, no strategy's decision uses
  it. The regime is the one reader's, from closes up to the day's close; the coin's move is read after the fact for
  the comparison only.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| C1 | **Flat:** profit per strategy about the same at every n (within 2 standard errors), box by box | measure 1, and the same above each strategy's own mean | the strategies are close to independent bets: more strategies in a box add profit at the same risk share; rule 5's 1 ÷ n cuts their size for nothing in money terms (it still caps risk) |
| C2 | **Falls with n:** less per strategy when many are active, more so when they are similar (measure 3) | measures 1 and 3 | crowding: they are the same bet; rule 4 is right to limit similar strategies, rule 5's 1 ÷ n is the right defence |
| C3 | **Rises with n:** more per strategy when several agree | measures 1 and 2 (agreeing above alone) | agreement confirms: a signal for sizing (more when several agree), which rule 5 does the opposite of; a topic card, not a change |
| C4 | **Explained by the market:** the pattern goes away within thirds of the coin's move | measure 4 | n is only a marker of strong days; neither rule 4 nor rule 5 is touched by it |
| C5 | **Mixed:** different by box, or too few coin-days at high n to say (standard errors larger than the differences) | measure 1's counts and errors | no rule change; say which boxes are readable |

## During the run
- `extract.py` read the 122 common records in about a minute; `analyse.py` (measures 1 to 4) in about 2 minutes;
  one defect fixed before any reading (the path to the coins' daily files).
- **Added after reading `results.md`, said here because they were not in the method written before:**
  (1) `control.py`: measure 4 as written (thirds of the coin's move size) does not separate "the coin moves more" from
  "the coin moves in the strategies' direction", and the "above own mean" column is pulled down on quiet days by
  construction; so the coin's move **in the box's direction**, and the same with its coin and calendar year's mean
  removed (so that "more strategies long in a bull year" is taken out), and the combination by n year by year.
  (2) `similarity_rule4.py`: measure 3's coin-day correlation is 0.77 to 0.88 in every box (`results.md`, 3a), because
  two positions on the same coin and day both earn that coin's move: it cannot tell strategies apart (99.97 % of the
  122's coin-days with n ≥ 2 fall in "0.6+"). Measure 3 is redone with rule 4's own correlation
  (`combine.shared_days_correlation`, its 365 days).

## Reading
(2026-12-02, about 11:25 Paris; `topics/57_review/combination_picture/crowding/`: `results.md`, `control.md`,
`similarity_rule4.md`, `candidates.csv`)

**Marks first:** of the 122 candidates, **84** are confirmed and paying on their common record; of v7's 19, **7**
(the other 12 are confirmed but "not profitable enough", or inconclusive, on it). Every table is given for the 122, the
84 and v7's 19. Returns are in % per coin-day (0.10 = a tenth of one percent); ± is one standard error by day.

**Outcome: two different answers, by the set of strategies.**
- **v7's 19 (unrelated by rule 4): C3, profit rises with n: agreement confirms.** Not explained by the market's
  size of move (C4 no) nor by the year.
- **The 122 (and the 84): flat once the coin and year are taken out (C1/C4), with a crowding sign at rule 4's
  similarity (C2, partly).** Their n counts mostly copies of one idea.

**1. v7's 19, all boxes (`results.md`, `control.md`)**
| n active in the box | coin-days | per strategy % | ± | combination > 0 | the coin's move in the box's direction % | same, its coin-year's mean removed % | ± |
|---|---|---|---|---|---|---|---|
| 1 | 26,373 | -0.030 | 0.028 | 49 % | -0.033 | -0.080 | 0.052 |
| 2 | 11,969 | +0.088 | 0.039 | 50 % | +0.153 | +0.005 | 0.073 |
| 3 | 6,189 | +0.134 | 0.051 | 50 % | +0.219 | -0.029 | 0.099 |
| 4-5 | 5,709 | +0.315 | 0.054 | 52 % | +0.508 | +0.209 | 0.097 |
| 6-9 | 1,312 | +0.752 | 0.123 | 55 % | +1.156 | +0.794 | 0.207 |
(10+: 2 coin-days.) Box by box, the rise is in the long boxes: 5 of the 6 rise from n = 1 to 4-5 or 6-9 (e.g.
"choppy calm long" +0.057 at 1, +0.960 at 6-9; "falling agitated long" flat until 6-9). The short boxes rarely
hold 2 or more (n = 2 above n = 1 in 5 of 6, on 300 to 1,300 coin-days). Year by year, n 4-9 earns more than n = 1
in 10 of 11 years (2025 by 0.03 only; 2026 lower). The coin's move **size** barely grows with n (3.27 % to 3.87 %):
the strategies do not earn more because the coin moves more, but because **it moves in the direction they agree on**,
still +0.79 % at 6-9 with the coin and year's mean removed.

**2. The 122 candidates, all boxes**
| n | coin-days | per strategy % | above its own mean % | ± | the coin's move in the box's direction, coin-year removed % | ± |
|---|---|---|---|---|---|---|
| 1 | 5,132 | -0.050 | -0.080 | 0.041 | +0.109 | 0.099 |
| 2 | 3,708 | -0.063 | -0.102 | 0.036 | +0.074 | 0.103 |
| 3 | 3,770 | -0.067 | -0.093 | 0.033 | +0.030 | 0.098 |
| 4-5 | 11,037 | -0.097 | -0.107 | 0.028 | -0.145 | 0.071 |
| 6-9 | 16,731 | +0.017 | -0.029 | 0.032 | +0.037 | 0.067 |
| 10+ | 35,290 | +0.198 | +0.010 | 0.037 | +0.001 | 0.062 |
The rise at 10+ is the period: with the coin and year's mean removed, the coin's move is +0.001 at 10+ against
+0.109 at 1. The 84 confirmed and paying give the same shape (per strategy -0.048 at 1, +0.213 at 10+; coin-year
removed +0.076 and -0.018). Crowding is heavy: in the long boxes, 33 to 55 candidates are active together on average.

**3. Agreement (every active strategy of the coin-day)**
| | v7: strategy-coin-days | v7: per strategy % | v7: above own mean % (±) | 122: strategy-coin-days | 122: per strategy % | 122: above own mean % (±) |
|---|---|---|---|---|---|---|
| alone | 10,654 | +0.010 | -0.074 (0.043) | 316 | +0.026 | -0.114 (0.208) |
| agreeing (2+, one side) | 53,286 | +0.299 | +0.089 (0.039) | 454,537 | +0.360 | +0.155 (0.054) |
| disagreeing (both sides) | 38,266 | +0.052 | -0.104 (0.021) | 899,440 | +0.069 | -0.078 (0.028) |
Days when strategies agree earn more per strategy than days alone or split, in both sets; for the 122, two thirds of
the active strategy-coin-days have a candidate on the other side of the same coin.

**4. Similarity (rule 4's correlation; `similarity_rule4.md`)**
| mean pair correlation | 122: strategy-coin-days | 122: above own mean % | ± | v7: strategy-coin-days | v7: above own mean % | ± |
|---|---|---|---|---|---|---|
| under 0.2 | 700 | -0.181 | 0.120 | 14,603 | -0.025 | 0.047 |
| 0.2-0.4 | 7,090 | +0.101 | 0.083 | 48,667 | +0.094 | 0.051 |
| 0.4-0.6 | 264,212 | +0.096 | 0.038 | 9,211 | -0.110 | 0.061 |
| 0.6+ | 1,076,821 | -0.024 | 0.033 | 0 | | |
The 122's pairs: 6,646 measured, mean 0.46, 2,624 at 0.6 or more; v7's: 142, mean 0.16, none at 0.6. Among the 122,
coin-days crowded with similar strategies (0.6+) earn about 0.12 % less per strategy than at 0.2-0.6 (about 2.5
standard errors). In v7 no trend with similarity.

**What it would mean for the rules (none is changed by a picture)**
- **Rule 4 (similarity): supported.** Without it, n counts copies, adds nothing once the period is taken out, and
  the most similar crowds earn less; after it, n becomes information (C3). The provisional 0.6 is not tested here
  against 0.5 (the 0.4-0.6 band is not worse than 0.2-0.4 for the 122; for v7 it is lower, on 9,211 coin-days).
- **Rule 5 (weights 1 ÷ n of the most crowded box):** the picture shows **no crowding loss** among v7's strategies:
  profit per strategy rises, not falls, when several are active. So 1 ÷ n is not a defence against crowding there;
  it is a cap (a box never holds more than one full position). Because each strategy keeps its fixed weight, a
  coin-day where k strategies agree already carries k ÷ n of a position: the portfolio already puts more money on
  agreement days. Sizing **by** agreement (more when several distinct strategies agree) would be a new rule, read
  here on the same data that chose v7: a topic for the operator, not a change.

**Step back: what does it show, and what one change would a practitioner make?** On v7's records, distinct
strategies taking the same side of one coin-day mark days when the coin moves their way the next day; among the
raw candidates, the count mostly measures how many variants of one idea fire, and adds nothing beyond the period. A
practitioner would not change a rule from this: they would first check that the agreement effect holds on data that
did not choose v7's strategies (the unseen coins, kept closed here), because the 19 were admitted for earning in their
boxes on these same records. The one change proposed: a topic card "agreement as a sizing input", to test on the
unseen coins once, before any rule.

**Untested** (the words of the question, one by one):
- **Out of sample:** everything here is in-sample (v7 was chosen on these records); the final and unseen coins were
  not opened.
- **"Active":** a position at the day's close; an hourly or 4-hour book trading inside a day and flat at its close is
  not counted (`boxes.read_book`'s convention). Not measured how many such days there are.
- **"Profitability":** the record's value as the engine wrote it (its costs); no separate cost per extra position; no
  risk per coin-day (only means, shares > 0 and errors).
- **The per-box readings at high n** for the short boxes: too few coin-days (n ≥ 4 under 100 in every short box of v7).
- **"What the strategies earn beyond the coin's move"** falls with n in v7 (-0.07 at 2, -0.42 at 6-9, `control.md`):
  read as positions smaller than a full one capturing part of a larger move; not checked position by position.
- **Rule 4 at 0.5 against 0.6, and weights by agreement:** not built, not measured as portfolios (the other two
  sessions work on portfolio variants).
