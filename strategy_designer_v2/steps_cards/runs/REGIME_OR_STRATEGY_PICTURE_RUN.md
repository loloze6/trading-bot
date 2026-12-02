# REGIME_OR_STRATEGY_PICTURE (2026-12-01): when a result is bad, did the regime fail or the strategy?

A picture: readings of finished records only. No backtest, no model call, no change to the workflow's code or cards.
Scripts and results: `topics/57_review/regime_or_strategy/`. Asked by the operator, 2026-12-01: "in the research
workflow we do not have a way to see whether the regime or the strategy explains a bad result. Note the possible
ways/tools to indicate whether it is the regime or the strategy failing; try different ones. Think standard, clean,
not a patch but a reusable rule."

## Purpose
Three questions, answered with numbers:
- **Q1, the direction.** `common/direction.md` and the portfolio's analysis say "falling calm, long". How does the rule
  reach it on v6 and on the one-generation portfolio (`runs/portfolio_rules_quick/one_generation.json`, "no rule 3,
  shared days 0.6")? Does it point where the money is lost and could be earned in the weak and the falling-market
  windows? If not, which word of the rule is at fault, and what would a standard correction be (proposed, not built)?
- **Q2, the turn.** Of the long positions that lose in falling-market windows, how much of the loss sits in the days
  before the coin's label leaves "rising" or "choppy" for "falling" (the label lagging)?
- **The deliverable: a standard way to say "regime or strategy".** Several candidate measures of "the coin was really
  in the regime", each splitting the same results; which one to make the standard, and the tool it would be.

## The business definition, before any formula
A strategy written for a regime acts only on the days the label says the coin is in that regime. When it loses, there
are two different reasons:
- **(a) the regime failed:** the coin was not really in that regime on those days (the label was late or wrong);
- **(b) the strategy failed:** the coin was in that regime, and the strategy lost anyway.
A diagnostic splits any result (one strategy's record, or a portfolio's contributions, over any period) between the
two. It needs one thing the workflow does not have: **a reading of the regime the coin was really in, made after the
fact** (the label known at the close cannot judge itself). "Really" can only be read with later prices, so the reading
is a diagnostic, never an input to a decision.

Words used below:
- **A label:** the regime the rule in force gives a coin at a day's close (`common/regime.md`); the box of a coin-day is
  the label at the previous close and the side held then (`common/contribution.md`).
- **Label right / wrong:** a candidate measure's verdict on one coin-day's label (its trend element: rising, choppy,
  falling); **undetermined** when the measure cannot read that day (not enough later data).
- **A falling-market window:** a window where holding the portfolio's coins (equal weight, its coin-days) loses more
  than 10 %; a rising-market window, gains more than 10 % (`PORTFOLIO_RULES_QUICK_RUN.md`, "Deeper reading").
- **Points:** sums of contributions (`common/contribution.md`), in percentage points of the portfolio's sum of daily
  returns.

## Expected outcomes (written before any number)
**Q1**
| # | Outcome | Shown by | Meaning |
|---|---|---|---|
| D1 | The rule points where a practitioner looks | the recommended box is where the weak windows lose, or where money was there to take and not taken | the direction is sound |
| D2 | It points by the market's days, not by the money | falling calm wins on its share of days; the losses sit in other boxes (longs labelled rising or choppy); the side chosen by the tie-break, not by where money was | "need" measures time, not loss or opportunity: the word at fault is **need** (and the side) |

**Q2**
| # | Outcome | Shown by | Meaning |
|---|---|---|---|
| T1 | The regime lags at turns | most of the long losses (over half) sit within 20 days (the rule's confirmation length) before a change of label, or within 60 days before the coin enters "falling" | the regime's rule is late: improve its reading at turns, or write ideas for the turn |
| T2 | The losses are spread | the long losses are spread across distances like the coin-days are | the labels are not the problem: longs lose inside a falling market whatever the label; strategies for falling markets are missing |

**The candidates**
| # | Outcome | Meaning |
|---|---|---|
| S1 | The candidates agree (same side of 50 % on each split; within about 15 points of share of the losses) | one simple measure can be the standard |
| S2 | They disagree | "regime or strategy" depends on how "really in the regime" is read: the standard must be chosen on its definition, and the others shown beside |

## Method
Scripts in `topics/57_review/regime_or_strategy/` (pinned venv, pandas 2.3.3; about 3 minutes in all):
`coin_day_truth.py` (one row per coin and day: the label and each candidate's reading), `diagnose.py` (the splits, Q1's
money by box, Q2), `extra.py` (Q1's need against the money, Q2's noise, candidate 5, agreement, stability). Readings in
`out/*.md` and `out/split.csv` (the full 2x2 of every split); the large working files are left out of git
(`out/.gitignore`; rebuilt by the scripts).
- **The results split.** The portfolio's contributions by the analysis's own functions (`analyse_portfolio.contributions`,
  `periods`; the regime read by `boxes.day_regimes`); each row's label is the coin's regime at the previous close (the
  box's). For one strategy: the same, as a portfolio of that strategy alone (weight 1, the mean over its coins).
- **Sets:** (i) longs in falling-market windows; (i') the same, labelled rising or choppy; (ii) every boxed position in
  the weak windows; (ii') in falling-market windows; (iv) all windows. Portfolios: v6 (11 strategies, 3 of them
  old-state: 060-01.g1.d2.d1, 035-01, 045-01) and the one generation (19, none old-state). Single strategies: 038-02
  (rising, replay), 070-01.b1.b1 (falling calm short, replay, failed step 6 on the 25 coins), 001-01 (paying_rerun,
  naming no market), 074-01.b1.d2 (naming no market, v6's largest weight, in practice short in falling markets).
- **The label checked is the trend element** (rising, choppy, falling); the agitation element is not diagnosed (untested).
- **The candidates**, each giving every coin-day's label a verdict, right, wrong or undetermined:

| # | Candidate | Label wrong when | New number? |
|---|---|---|---|
| 0 | **The rule's own later verdict** (added): the rule in force, its 20-day confirmation read on the 20 closes from the day on (the label it gives 19 days later) | that later label differs | none (the rule's 20) |
| 1 | Hindsight, the rule on a centred window: the close against its centred 200-day mean, all of the 21 closes around the day above / under | the centred state differs | the centring (21 days) |
| 1b | Hindsight, the move: the log move of the 20 days after the held day; rising right if up, falling right if down, choppy right if within one expected swing (the 90-day daily swing times the root of 20) | it goes the other way | the band (one swing) |
| 2 | Distance to a change: the first and last 20 days of a label's period | within 20 days of a change, either side | none (the rule's 20) |
| 2b | Only the 20 days before a change | a change within the next 20 days | none |
| 3 / 3b | A faster rule (100-day mean, held 10 days) / a slower one (200-day mean, held 40 days), known at the close | it disagrees | the variant's lengths |
| 4 / 4b | The market's label (the rule on the equal-weight basket of the 25 coins) / BTC's, known at the close | it disagrees | none |
| 5 | The label's own truth: what the coin does over the next 5, 20, 60 days after each label; how often a period ends within 20 days | (a property of the rule, not a verdict per day) | none |

- **The split of a result** (the 2x2): for each verdict, the points earned (days with a positive contribution), lost,
  the **net**, and the coin-days. **The net is what is read, with its noise: one standard error, computed day by day**
  (each day's contributions summed; days as the independent unit; positions held several days make it too small, so it
  is a floor). Why the net and not the losses: a result is the sum of many days that earn and lose; v6's longs in
  falling-market windows earned +146.9 and lost -149.2 points for a net of -2.2: the gross loss on "wrong" days only
  repeats the share of wrong days (the column "gross loss on wrong-label days" in `out/split.md` tracks "wrong share of
  coin-days" within a few points everywhere).
- **Q1:** the rule's table (`direction.json` for v6; recomputed by the analysis's own functions on the one generation's
  122 candidates and its 7 weak windows), beside **the money by box and side**: what a full position on that side would
  have made on the portfolio's coin-days labelled that regime (holding's return at the coin-day, divided by the day's
  coin count, as a contribution is), and what the portfolio took there.
- **Q2:** the longs of (i') by the days until the coin's label next becomes falling, next changes, last changed.

**Why this cannot leak, and why none of it may feed a decision.** Every column named `hindsight_...` uses closes after
the day on purpose: it judges a label after the fact. It is computed in this picture's scripts only, named so that no
step can mistake it for the regime in force (`known_...` columns, the label and the variants, use closes up to the
day's close). Prices are cut at the last day of the research windows; the final coins and the sealed holdout are not
read.

## Reading
### The candidates, on the same records (deliverable)
**The net split by the rule's own later verdict (candidate 0), the one proposed as the standard** (points; ± one
standard error; "regime" = net on the days the label was late, "strategy" = net on the days it held):

| Result | Net | Coin-days | Label late: share of days | **Regime's part** | **Strategy's part** | Reading |
|---|---|---|---|---|---|---|
| 038-02 (rising), all windows | +222.2 | 7,185 | 15 % | **-47.0 ± 8.3** | **+267.7 ± 47.4** | earns while its label holds; every loss is at the turns |
| 038-02, falling-market windows | -15.6 | 2,205 | 30 % | **-22.3 ± 5.3** | +6.7 ± 8.9 | **the regime failed** |
| 070-01.b1.b1 (falling calm short, failed step 6 on 25 coins), all windows | +49.4 | 1,187 | 15 % | **-14.4 ± 6.8** | +64.0 ± 23.0 | earns while falling holds; its losses are at the end of falls: **the regime**, not the idea |
| 001-01 (naming no market), falling-market windows | -37.2 | 5,747 | 24 % | +22.7 ± 8.2 | **-59.9 ± 15.7** | **the strategy**: long on coins rightly labelled falling (it has no regime) |
| 074-01.b1.d2 (naming no market, short), falling-market windows | +39.6 | 1,600 | 20 % | +6.3 ± 3.8 | +33.3 ± 13.0 | earns in both |
| v6, longs labelled rising or choppy, falling-market windows (i') | -3.7 | 12,498 | 42 % | **-4.2 ± 3.8** | +0.5 ± 4.8 | regime, within noise |
| one generation, the same (i') | -3.0 | 15,633 | 39 % | **-3.8 ± 2.9** | +0.8 ± 4.0 | regime, within noise |
| v6, every longs in falling-market windows (i) | -2.2 | 25,800 | 26 % | +7.2 ± 4.4 | -9.5 ± 9.5 | noise (the rightly-labelled falling longs lose, the late ones earn) |
| v6, (i) without the 3 old-state strategies | -4.5 | 15,995 | 25 % | +7.7 ± 3.2 | -12.2 ± 6.8 | as above |
| v6, weak windows, every boxed position (ii) | -1.0 | 17,512 | 32 % | +2.5 ± 2.6 | -3.7 ± 3.8 | noise: the boxed positions do not make the weak windows weak |
| one generation, weak windows (ii) | +0.1 | 29,840 | 28 % | +4.2 ± 2.5 | -4.8 ± 4.7 | noise |
| v6, all windows, every boxed position (iv) | +145.4 | 82,723 | 27 % | +71.1 ± 13.5 | +74.2 ± 19.0 | late-label days earn more per coin-day (+3.2 against +1.2 per 1,000) |

**The same splits by every candidate** (net on label-wrong / label-right days; full tables in `out/split.md`):

| Result | 0. later verdict | 1. centred | 1b. move | 2. edges | 2b. before a change | 3. fast | 3b. slow | 4. market | 4b. BTC |
|---|---|---|---|---|---|---|---|---|---|
| 038-02, falling-market windows (-15.6) | **-22.3 / +6.7** | -13.4 / -2.2 | -17.7 / +2.1 | -16.2 / +0.6 | -22.7 / +7.1 | -8.5 / -7.1 | +2.9 / -18.4 | -1.6 / -14.0 | -1.6 / -14.0 |
| 070-01.b1.b1, all windows (+49.4) | **-14.4 / +64.0** | +47.9 / +0.5 | +22.1 / +27.3 | -7.1 / +56.5 | -14.8 / +64.2 | -3.0 / +52.4 | +7.0 / +42.5 | -3.2 / +52.6 | -3.1 / +52.6 |
| 001-01, falling-market windows (-37.2) | **+22.7 / -59.9** | -25.0 / -12.2 | -18.5 / -18.8 | +2.1 / -39.3 | +13.9 / -51.1 | -18.6 / -18.6 | +0.4 / -37.6 | -12.9 / -24.3 | -17.8 / -19.5 |
| one generation (i') (-3.0) | **-3.8 / +0.8** | -4.0 / +1.1 | -1.7 / -1.3 | -2.6 / -0.4 | -2.9 / -0.1 | -2.7 / -0.3 | +0.5 / -3.5 | +0.6 / -3.6 | -2.9 / -0.1 |
| v6 (i) (-2.2) | **+7.2 / -9.5** | -3.3 / +1.1 | -5.0 / +2.8 | +5.9 / -8.1 | +7.8 / -10.0 | -4.1 / +1.8 | +0.5 / -2.7 | +1.0 / -3.3 | -3.3 / +1.0 |

**Agreement, coin-day by coin-day** (v6's boxed coin-days, % with the same verdict; `out/candidates_agreement.md`):
0 and 2b agree on **96 %** (they are nearly the same reading: a label that the rule changes within 20 days); 0 and 2,
81 %; 0 and the fast rule 73 %; 0 and the market or BTC 64 to 65 %; 0 and the move 58 %; 0 and the centred window
48 %. The centred window agrees with nothing above 57 %.

**Stability, the two halves of the windows** (w1-w16 / w17-w32, v6, every boxed position): candidate 0 calls 22 % /
29 % of the coin-days late; 2b 25 % / 32 %; the centred window 63 % / 48 %; the market 23 % / 38 %; BTC 24 % / 43 %.

**Candidate 5, the label's own truth** (25 coins, every day of the research span; `out/label_truth.md`):

| Label | Coin-days | Next 20 days: mean | up | Next 60 days: mean | up |
|---|---|---|---|---|---|
| rising | 17,667 | +4.9 % | 46 % | +16.0 % | 45 % |
| choppy | 13,129 | +2.9 % | 46 % | +13.6 % | 47 % |
| falling | 25,110 | +1.8 % | 47 % | +6.0 % | 46 % |
| every day | 61,354 | +4.1 % | 47 % | +14.4 % | 47 % |

| Trend label's periods | Completed | Median length | Ended within 20 days | ... and went back |
|---|---|---|---|---|
| rising | 207 | 52 days | 28 % | 27 % |
| choppy | 423 | 25 | 35 % | 6 % |
| falling | 221 | 62 | 24 % | 24 % |
The label describes the past more than it tells the future: after "falling" the coin still gains +1.8 % over 20 days
on average, and the share of coins up after 20 days is 46 to 47 % whatever the label. A quarter of rising and falling
periods end within 20 days and come back (false changes).

**What each candidate is, read on its definition:**
| # | Says whether the coin was in the regime? | Verdict |
|---|---|---|
| 0 | yes, by the rule's own definition and numbers, only read with the 20 days that follow | **the standard**: one rule, no new number, agrees 96 % with the simplest reading (2b), stable (22 % / 29 %), undetermined only in the last 19 days of the data |
| 1 | no: a price under its centred mean is a local high or low, not a direction (in a strong rise the price sits under the centred mean, the future being higher): 63 % of the first half's days "wrong", 038-02 earning +219 on "wrong" days | rejected |
| 1b | partly: it asks "did the price go the label's way?", which for a long or a short book is nearly its own result (circular), and a 20-day move is noisy (46 to 47 % up whatever the label) | information only |
| 2 / 2b | 2b is candidate 0 said in days (a change within 20 days); 2 adds the 20 days after a change, which the rule has already confirmed | 2b: the same as 0; 2 dropped |
| 3, 3b, 4, 4b | no: known at the close, they lag as the rule does; they say "another rule disagreed", not "the coin was elsewhere" | a second opinion at the close, for improving the rule (a reading for B20-type questions), not a diagnostic |
| 5 | a property of the rule, not of a day | shown beside, once per rule |
Expected outcome: **S2** (the candidates disagree: on 038-02's falling windows the regime's part goes from -22.3 to
-1.6 points across them), **with a resolution**: the two candidates that read the regime's own definition (0 and 2b)
agree, and the others measure something else.

### Q1. The direction: by days, not by money
How the rule reaches "falling calm, long": **need** is the market's share of the regime on the weak windows, the same for
the long and the short side; **supply** is the number of strategies naming that regime exactly, on the side; score =
need / (1 + supply).
| Portfolio | Weak windows | need of falling calm (both sides) | supply long / short | score long / short | the next box |
|---|---|---|---|---|---|
| v6 | w18, w28, w30, w32 | 0.28 (the largest) | 0 / 1 | **0.28** / 0.14 | choppy calm, 0.17 |
| one generation | w12, w18, w21, w28, w30, w31, w32 | 0.41 (the largest) | 0 / 1 | **0.41** / 0.20 | falling calm short, 0.20 |
The long side wins because one strategy of the map names "falling calm" on the short side and none on the long side,
not because of any money (v6's own earner there, 074-01.b1.d2, names no market and is not counted).

**Where the money was** (a full position on every portfolio coin-day of the box; points; `out/q1_need_vs_money.md`):
| Box | v6 weak windows: money there / the portfolio took | one generation weak windows | falling-market windows (both): money there / v6 took / one generation took |
|---|---|---|---|
| **falling calm long** (the rule's choice) | **-6.8** / +1.0 | **-39.6** / -0.5 | **-149.2** / -0.5 / -1.8 |
| falling calm short | +6.8 / +0.4 | **+39.6** / +2.5 | **+149.2** / +23.0 / +12.5 |
| rising agitated short | **+14.8** / +0.7 | +22.4 / +0.4 | +63.9 / +3.2 / +1.4 |
| choppy calm short | +5.1 / +0.6 | +15.5 / +1.4 | +47.4 / +3.2 / +2.6 |
| rising agitated long | -14.8 / **-3.5** | -22.4 / -1.6 | -63.9 / -3.3 / -1.3 |
| choppy calm long | -5.1 / -1.8 | -15.5 / -1.8 | -47.4 / -1.8 / -2.4 |
In the weak windows a full long loses in every regime (v6) or every regime but falling agitated (one generation,
+1.0); in the falling-market windows in every regime but falling agitated (+25.7). The money is on the short side; the portfolio's long losses are where the coin was labelled rising agitated, choppy calm, rising calm.
**Split by the label's later verdict**, the money in a box is of two kinds: v6's weak windows, rising agitated short:
+14.8 points, **+14.7 of them on late labels** (coins still called rising that were turning); falling calm short, one
generation's weak windows: +83.3 on right labels, -43.7 on late ones.

**Outcome D2.** The rule points at a box where a full position loses (-149 points in the falling-market windows). The
words at fault:
- **need**: it counts days (where the market is), not money (what a position there makes), and it is **the same for
  both sides**, so the side is chosen by supply alone;
- **supply**: it counts strategies by the regime **their idea names**, while the need and the losses are counted by
  the regime **of the coin-day**; v6's falling calm short is served (+23.0 points in falling-market windows) by a
  strategy naming no market (074-01.b1.d2), which the supply does not see.
**A standard correction (proposed, not built):** the practice of performance attribution against a benchmark (the
money there to take, the money taken). For each box, on the weak windows: **need = the money a full position on that
side would have made on the portfolio's coin-days in the box** (holding's side-signed return, as a contribution is
counted), **supply = what the portfolio already takes there** (its contribution in the box); score = need minus supply,
the money left; and beside it the money's split by the label's later verdict (right: a specialist can take it; late:
only a better regime reading or an idea for the turn can). On today's numbers it would point at **rising agitated,
short** for v6 (+14.8 - 0.7; almost all of it on late labels: a turn, not a regime) and **falling calm, short** for the
one generation (+39.6 - 2.5; +83 on right labels). Gain: the target follows the money and its side. Effort: small (the
analysis already holds holding per coin-day and the contributions by box). Risk: the money of a box is read on the
weak windows chosen after the fact (as today's need); a box whose money is all at late labels invites a specialist that
cannot take it, hence the split shown beside.

### Q2. The turn: the long losses sit in the 40 days before the coin's label becomes falling
Longs labelled rising or choppy in falling-market windows, by days until the coin's label next becomes falling
(`out/q2_noise.md`, `out/q2_turn.md`):
| Days until falling | v6: coin-days | v6: net | one generation: coin-days | one generation: net |
|---|---|---|---|---|
| 0-20 | 20 % | **-7.9 ± 2.7** | 16 % | **-8.3 ± 2.1** |
| 0-40 | 40 % | **-12.4 ± 3.8** | 35 % | **-11.0 ± 3.0** |
| 41 and more (or never) | 60 % | +8.7 ± 4.9 | 65 % | +8.0 ± 4.1 |
| all | 12,498 | -3.7 | 15,633 | -3.0 |
- **Outcome T1.** The whole net loss and more (3 to 4 times it) sits in the 40 days before the label becomes falling;
  longs farther from a fall earn. By any change of label: 0-40 days, -6.9 (v6) and -5.3 (one generation); 41 and more,
  +3.2 and +2.3.
- **It is the choppy label, not the rising one:** a coin cannot go from rising to falling without 20 days of choppy
  (the rule's confirmation), so the losses 0-20 days before falling are on coins labelled choppy (v6: -7.3 of -7.9;
  one generation: -8.0 of -8.3). The label is not late to leave "rising" (it does so at the first close under the
  mean); it is late to say "falling" (20 more days), and longs held through that choppy stretch lose.
- By days since the last change, no pattern (0-20 days: +1.8 and +1.1).

## The proposal: a standard "regime or strategy" (not built; the operator's go)
**Business definition (for `common/regime.md`, a new section "A label's later verdict"):** *a coin-day's label held
when the same rule, reading the closes from that day to the end of its confirmation length, gives the same state; it
was late otherwise. A result made under a label that held, and lost, is the strategy's; a result made under a label
that was late is the regime's.* It is the rule's own definition with its confirmation window read after the day
instead of before: no new number (20 days, the rule's), one value per element (trend and agitation), undetermined in
the last 19 days of the data. **It uses later prices: it is read after the fact only; it never feeds a decision**
(columns named `hindsight_trend`, `hindsight_agitation`, never `regime_...`; the contract's rule 3 lists who may read
them: the readers below, nobody before a decision).

**The tool:**
| Part | Where | What |
|---|---|---|
| The calculation | `common/regime.py`, one function beside `coin_regime` | the later verdict = the states 19 bars later (in days), per element; one place, as the regime itself |
| The split | a reader beside the portfolio's analysis (`orchestration/portfolio_analysis/helper/`), usable on a portfolio version and on **one record** | any result's net on held / late labels, with coin-days and one standard error by day; by box, by window |
| In the analysis | a column of `contributions.csv.gz` (held / late) and one table by box | the direction's money split (Q1) |
| For step 7 | one line read from the record | "this strategy's loss is the regime's / the strategy's / noise" |

**What it lets the workflow decide:**
| Reading | Decision it supports |
|---|---|
| The loss is the regime's (038-02 in falling markets; 070-01.b1.b1) | do not drop the idea for it: the lever is the regime's reading at turns, or an idea written for the turn |
| The loss is the strategy's (001-01's longs on coins rightly labelled falling) | the idea fails where it trades: a variant or a regime for it |
| A box's money is at late labels (rising agitated short in v6's weak windows) | the next run writes ideas for the turn, not a specialist of the box |
| The share of money at late labels, rule by rule | a measure for improving the regime's rule (B20's question), read after the fact |
Gain: losses at turns stop being read as failed ideas (the falling specialists that failed on the 25 coins are the
first case to reread). Effort: small (a shift of existing states; one split; tests on hand-made records). Risk: a
`hindsight_` column read before a decision (guard: the name, the contract's reader list, a test that no step 3 to 6
code reads it); small nets inside their noise (the standard error printed beside every split).

## What is untested
- The agitation element (calm / agitated): not diagnosed; 070-01.b1.b1's "calm" not checked.
- The standard error treats days as independent; positions held several days make it too small.
- Other lengths for candidate 0 than the rule's 20 (on purpose: no new number).
- Hourly and four-hour books: their record's label equals the daily label on 99.0 to 99.8 % of the boxed rows; the
  verdict is read on the daily rule.
- "Falling-market window" uses the -10 % of `PORTFOLIO_RULES_QUICK_RUN.md`, not a rule of the workflow.
- The money by box (Q1) is holding's, not what a strategy could take; v6's results include its 3 old-state strategies
  (shown without them for (i): -4.5, regime +7.7 ± 3.2, strategy -12.2 ± 6.8).
- No unseen coins, no final coins, no holdout.

## Step back
**What does it show?** (1) The losses of the regime strategies we have are at the turns: 038-02 earns while its label
holds (+268) and loses only on late labels (-47); the falling calm short that failed on the 25 coins earns while its
label holds (+64) and loses on late labels (-14). The research has been reading these as failed ideas. (2) The
portfolio's longs in falling markets lose only in the 40 days before the label says "falling" (the choppy stretch);
the amounts are small (-11 to -12 points ± 3 to 4). (3) The weak windows are not made weak by the boxed positions
(their net is -1.0 and +0.1, within noise); what they lack is an earner, and the money there is on the short side, while
the direction points at falling calm long, a box where a full long loses.
**The one change a practitioner would make:** make the direction read the money, side by side (the money a position
would have made in the box minus what the portfolio took), with the later verdict's split beside it, so that the next
run's target is where money was left, and says whether it was left at turns. Proposed for the operator's go, with the
shared definition above; nothing built.
