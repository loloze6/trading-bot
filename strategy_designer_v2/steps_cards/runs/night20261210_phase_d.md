# Night 2026-12-10, phase D: are tonight's real and paying strategies admitted, and does the judge say they help?

(Session `night20261210_phase_d`, branch of the same name, from `ccr-6624e33e-aakrpv` at 57072e0392b; written before
running, 2026-12-11.)

## Purpose
The research run `night20261210_c2a_run` (direction H007: rises confirmed by heavy volume carry on) has two ideas
confirmed by step 5 and paying by step 6: `122-01_heavy-volume-up-day-continues` and
`122-03.e3_calm-uptrend-volume-surge-continues`. Phase D of the night (`NIGHT_20261210_REASONING_DIRECTION_RUN.md`):
1. merge the run's branch as it stands (`night_merge`, `--no-tests`): the register rebuilt, `update.py` builds a
   version if the candidates changed; read whether the portfolio's rules admit either strategy, or the rule that left
   it out (the version's `left_out` lines);
2. the judge's `add` of each on the live portfolio (v8, 24 coins): the return at the accepted fall (all years, from
   2022), Calmar, worst fall, Sharpe, size, and the verdict.

## Expected outcomes (written before)
1. **Admitted and helps:** a new version holds one or both, and the judge's `add` gives a higher return at the
   accepted fall on all years and from 2022: the night's success criterion met.
2. **Left out by the rules, or does not help** (the most likely, by the baseline of 2026-12-08: 1 real and paying,
   0 admitted): both strategies are long in rising markets, boxes the portfolio already fills; rule 4 (correlated with
   a held strategy on the shared boxes' days) or rule 2 (a box with a return shown negative on the common record) leaves
   them out, and/or the judge says "does not help" (the effect is already in the book).
3. **The judge cannot take a candidate:** not in a version's candidates or the register, or no common record on the
   portfolio's coins; said exactly.
4. **The merge stops** on a conflict no rule covers: reported, nothing judged until solved.

## Findings (2026-12-11, about 07:00 Paris)
**Outcome 2 happened: both strategies are real and paying, but the rules leave them out and the judge says they do
not help.** The night's success criterion is not met by these two.

### 1. The merge and the version
- `night_merge origin/night20261210_c2a_run --no-tests` (the run's branch at 4b07d7691a4, still running): merged with
  0 conflicts (e384b0b5c65); register rebuilt over 456 books (1c4644f1b29, about 45 min).
- **What failed:** the helper was started as a background command with a 30 min limit and was killed during
  `update.py`, after it had written `v22/portfolio.json` and its INDEX line but before the version's analysis. The
  partial v22 was removed and `update.py` run again alone (the helper's last step, the same call, 3 min): its v22 equals the
  partial one (same held strategies, same `left_out` lines), committed with its analysis.
- **v22** (built because: the list of candidates; 144 candidates, 17 held): **the same 17 strategies as v21**, same
  measures (Sharpe 1.986, +57.3 % a year). Neither strategy admitted. Both `left_out` lines are rule 4:
  - `related to paying_rerun_run__001-01_..._high-rsi-trend-continuation_1d in a shared box: night20261210_c2a_run__122-01_heavy-volume-up-day-continues_1d`
  - `related to paying_rerun_run__001-01_..._high-rsi-trend-continuation_1d in a shared box: night20261210_c2a_run__122-03.e3_calm-uptrend-volume-surge-continues_1d`
  - The numbers (computed again here with `combine.shared_days_correlation` on the common records, the rule's own
    function; bar 0.6, at least 365 days):
    | Strategy | Boxes shared with 001-01.a1.c1 | Days | Correlation |
    |---|---|---|---|
    | 122-01 | rising agitated long, rising calm long | 2,905 | 0.78 |
    | 122-03.e3 | rising calm long | 1,748 | 0.72 |
  In plain words: "a heavy-volume rise carries on" is, on the days it trades, nearly the same bet as the portfolio's
  "high RSI trend continuation" (001-01.a1.c1), which is already held.

### 2. The judge's `add` on the live portfolio (v8, 24 coins, 538 USD, accepted fall 40 %)
Change files: `{"kind": "add", ..., "candidate": "night20261210_c2a_run__<id>"}`. Both candidates in the register, with
common records on the 19 common coins (not on the 5 final coins, as the card says); rule 5 on the 15 held gives the
file's weights (check true). Run twice (during and after the register's rebuild): identical rows.
| | none (v8) | + 122-01 (weight 0.111) | + 122-03.e3 (weight 0.143) |
|---|---|---|---|
| Return at the accepted fall, all years | 0.4672 | 0.4574 | 0.4560 |
| Same, from 2022 | 0.2624 | 0.2403 | 0.2533 |
| Calmar, all / from 2022 | 2.712 / 1.523 | 2.693 / 1.415 | 2.627 / 1.460 |
| Worst fall (all years) | 17.23 % | 16.99 % | 17.35 % |
| Sharpe, all / from 2022 | 2.204 / 1.475 | 2.175 / 1.415 | 2.168 / 1.461 |
| Size | 0.9355 | 0.9403 | 0.9350 |
| Share of held coin-days it trades | | 9.2 % | 1.3 % |
| **Verdict** | | **does not help** (both return tests fail) | **does not help** (both fail) |

### Reading
The judge and the rules agree: the effect is real and pays on its own, but the portfolio already holds it
(001-01.a1.c1, rising boxes, long). Adding it lowers the return at the accepted fall by 1.0 to 2.2 points a year.
The direction H007 aimed at the gap "rising calm long −20 against holding" and found a strategy in that box, but one
that repeats a held bet. Aspect for the morning (step back, not a conclusion): the direction does not say which held
strategies already trade the box it targets, so the research cannot aim at what is *not* yet held there.

## Follow-up: the run's final state (asked by the designer, 2026-12-11 ~07:00 Paris)
`night20261210_c2a_run` finished (0be50d6c85e) with two more real and paying strategies:
`127-03.e1_stretched-rise-volume-burst-continues` and `127-01.e1.e1.e1_rising-above-mean-volume-continuation`. The same
procedure: `night_merge` of the final state (`--no-tests`), whether the rules admit any of the four, the judge's `add`
of the two new ones on v8.

### Expected outcomes (written before)
1. **The most likely:** both new ones are again long in rising boxes on volume, so rule 4 leaves them out (related to
   001-01.a1.c1 or to 122-01's family), and the judge says "does not help".
2. **One admitted:** a new version holds one of the four (e.g. 127-03.e1 if "stretched" places it in a box no held
   strategy trades); then the judge's verdict is read against the admission.
3. **The judge helps for one** while the rules leave it out (or the reverse): a disagreement to report, both numbers given.
4. **The merge stops** or the judge cannot take a candidate: said exactly.

### Findings (2026-12-11, about 08:00 Paris)
**Outcome 1 happened: none of the four admitted; the judge says "does not help" for both new ones**, one of them
narrowly (127-03.e1 helps on all years, fails from 2022).
- Merge of 0be50d6c85e: 4 conflicts resolved by rule (two `INDEX.md`, the register's `MATRIX.md` and `matrix.csv`),
  2a83ffac06e; register rebuilt over 458 books (0aa8fbad1bb); `update.py` built **v23** (600884621e8; the list of
  candidates, 146): **the same 17 held as v21 and v22**. The helper ran to the end this time (no tool limit).
- All four c2a strategies are left out by rule 4, each "related to `paying_rerun_run__001-01_..._high-rsi-trend-continuation_1d` in a shared box":
  | Strategy | Shared boxes with 001-01.a1.c1 | Days | Correlation (bar 0.6) |
  |---|---|---|---|
  | 122-01 | rising agitated long, rising calm long | 2,905 | 0.78 |
  | 122-03.e3 | rising calm long | 1,748 | 0.72 |
  | 127-03.e1 | rising agitated long, rising calm long | 2,905 | 0.85 |
  | 127-01.e1.e1.e1 | rising agitated long, rising calm long | 2,905 | 0.89 |
- The judge's `add` on v8 (run during and after the rebuild: identical rows):
  | | none (v8) | + 127-03.e1 (weight 0.111) | + 127-01.e1.e1.e1 (weight 0.111) |
  |---|---|---|---|
  | Return at the accepted fall, all years | 0.4672 | **0.4774** (higher) | 0.4575 |
  | Same, from 2022 | 0.2624 | 0.2555 | 0.2419 |
  | Calmar, all / from 2022 | 2.712 / 1.523 | 2.770 / 1.483 | 2.654 / 1.403 |
  | Worst fall | 17.23 % | 17.23 % | 17.24 % |
  | Sharpe, all / from 2022 | 2.204 / 1.475 | 2.169 / 1.442 | 2.191 / 1.425 |
  | Size | 0.9355 | 0.9775 | 0.9324 |
  | Share of held coin-days it trades | | 3.4 % | 6.0 % |
  | **Verdict** | | **does not help** (from 2022: 0.2555 not above 0.2624) | **does not help** (both fail) |

### Reading
Four real and paying strategies from one direction, all the same bet as one held strategy (correlations 0.72 to 0.89
on the days of the shared rising boxes). The rules and the judge agree on all four. 127-03.e1 is the one near miss:
+1.0 point a year on all years, −0.7 from 2022, so its gain sits before 2022. For the morning (an aspect, not a
conclusion): the direction should name the held strategies already in its target box, so that the ideas aim at what
they do not trade.

## Second follow-up: c2b's final state (asked by the designer, 2026-12-11 ~08:30 Paris)
`night20261210_c2b_run` (box falling agitated, long) finished (fc73e5a6429) with two real and paying strategies:
`122-02.d1_concentrated-fall-of-real-size` and `036-01.g1.b1_scaled-fall-rebound-more-coins`. Its components step
changed `trading-bot/` on its branch (standing go): `strategy_components.py` (+370 −51 lines against this branch), four
new specs and one changed spec (`BarsSinceLowComponent`). The same procedure.

### Expected outcomes (written before)
1. **One or both admitted** (the likeliest of the night): a long in falling agitated markets is a box the portfolio
   holds little of, so rule 4 has fewer held strategies to clash with; a new version adds it with a weight by rule 5.
   Then the judge's `add` decides whether it strengthens v8.
2. **Left out**: by rule 2 (a box shown losing on the common record) or rule 4 (related to a held rebound strategy),
   with its numbers.
3. **The merge stops** on the components file (an existing class, `BarsSinceLowComponent`, changed on this side and
   the branch: rule 8) or another conflict: reported exactly, nothing judged until solved.

### Findings (2026-12-11, about 09:45 Paris)
**Outcome 1 happened, and the night's success criterion is met: `122-02.d1_concentrated-fall-of-real-size` is real
(step 5), paying (step 6), admitted by the portfolio's rules (v24), and the judge says it makes the live portfolio
stronger (`add`: higher return at the accepted fall on all years and from 2022).**
- Merge of fc73e5a6429: 27 conflicts resolved by rule (0fbf9fff5ec). They were mostly the branch's own v22/v23
  version and analysis folders (rule 7: the merge's, not the branch's) and the register's files. Register rebuilt over
  461 books (52cf91cd694). `update.py` built **v24** (8e51c10805d). The helper ran to the end.
- **The `trading-bot/` code:** the merge brings c2b's components (`strategy_components.py` +370 −51 lines, four new
  specs, `BarsSinceLowComponent`'s spec changed). Git merged it with no conflict, and no class needed rule 8. Checked
  after the merge: the file parses, with 179 classes, each defined once. `tests/test_built_components.py`:
  154 passed. The full suites were not run (`--no-tests`, as asked).
- **v24** (built because: the list of candidates, 148): **18 strategies: v23's 17, unchanged weights, plus 122-02.d1,
  weight 0.1111, box falling agitated long.** Sharpe 2.006 against 1.986; +58.5 % a year against +57.3 % (INDEX line).
- **036-01.g1.b1 left out by rule 4:** `related to night20261210_c2b_run__122-02.d1_concentrated-fall-of-real-size_1d
  in a shared box`, with a correlation of 0.74 over 1,191 days of falling agitated long (bar 0.6). It is the same bet as
  its sibling, and the sibling came first in brief order.
- The judge's `add` on v8 (run during and after the rebuild: identical rows):
  | | none (v8) | + 122-02.d1 (weight 0.125) | + 036-01.g1.b1 (weight 0.125) |
  |---|---|---|---|
  | Return at the accepted fall, all years | 0.4672 | **0.4886** | 0.4637 |
  | Same, from 2022 | 0.2624 | **0.2749** | 0.2625 |
  | Calmar, all / from 2022 | 2.712 / 1.523 | 2.865 / 1.612 | 2.690 / 1.523 |
  | Worst fall | 17.23 % | 17.05 % | 17.24 % |
  | Sharpe, all / from 2022 | 2.204 / 1.475 | 2.217 / 1.485 | 2.213 / 1.482 |
  | Size | 0.9355 | 0.9662 | 0.9242 |
  | Share of held coin-days it trades | | 2.5 % | 2.6 % |
  | **Verdict** | | **helps** (every setting) | does not help (all years 0.4637 not above 0.4672) |
  The weight differs (judge 0.125 on v8's 15, version 0.111 on v24's 18) because rule 5 counts the strategies
  sharing its box in each set.

### Reading
The direction that worked is the one aimed at a box the portfolio holds little of (falling agitated, long): +2.1 points
a year at the accepted fall on all years, +1.3 from 2022, a slightly smaller worst fall. The rising-box direction
(c2a) gave four real and paying strategies, all the same bet as one held strategy. What is untested: 122-02.d1 on the
unseen dates (`unseen_test`) and the final coins, before it goes anywhere near live; the full test suites on the merged
branch.

## Measure (asked by the designer, 2026-12-13): what each strategy does in v8's 5 deepest falls
In the judge's frame (`judge.py`'s sizing and `Book.daily`'s arithmetic, split per strategy; the parts sum to the
day's return, checked; the add frame reproduces the judge's row: 0.4886, Calmar 2.865). Points = the strategy's
weighted, sized daily contribution summed over the fall's days (peak exclusive, trough inclusive), in % of the account.
"In position" = the share of the fall's coin-days (every coin-day of the book) where it holds a position.
Falls of v8 (sized, "none"): 1) 2025-07-22 to 2026-05-17, 17.2 %; 2) 2022-11-05 to 11-09, 13.4 %; 3) 2017-01-04 to
01-11, 12.5 %; 4) 2016-06-16 to 06-22, 12.5 %; 5) 2017-03-16 to 03-18, 12.3 %. Portfolio points: −18.2, −14.0, −12.9,
−13.1, −12.7; outside: +494.1.
- **122-02.d1** (add frame, weight 0.125): +0.45 in fall 1 (in position on 8.1 % of its coin-days), absent in falls 2
  to 5 (0 %); +5.31 outside (5.9 %). It **earns** in the one fall where it trades, and is absent from the four others.
- v8's 15 in the "none" frame: **none earns over the 5 falls taken together.** The worst: 018-05.b1 −16.9 and
  001-01.a1.c1 −14.4 (both in position on 62 to 89 % of the coin-days of falls 2 to 5). Nearly flat or absent:
  026-04 −0.02, 011-01.b2.b2.b1.d3.b1 −0.12, 077-01.b1 −0.63. The full table, with every number, is in the reply to
  the designer. Script not committed (a measure, no code change).
