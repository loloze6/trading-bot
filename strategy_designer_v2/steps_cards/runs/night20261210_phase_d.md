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
