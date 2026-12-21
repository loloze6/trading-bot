# C1221: the component harness and a feed with gaps (branch `c1221-harness-gaps`)

## State
2026-12-21: done. One commit on `c1221-harness-gaps` (from the working branch `892847c260e`), pushed, nothing merged.
For the designer's review, then his merge; the funding run then takes it.

## For the operator
**What went wrong.** The funding run asked 4 times for "funding against its own past". Every attempt failed one check:
"on real data, a value on every bar once warm". It failed only on OCEANUSD (524 days) and STORJUSD (91 days), and even
at the default settings, because those coins' funding files have gaps. Since topic 77, a measure whose input is missing
gives no value, on purpose. So the check asked for something the rule forbids.

**The rule, in one line.** Once warm, a value on every day where every input the component reads is there; a day with
an input missing may have none, and is counted.

**The proof.**
| Check | Result |
|---|---|
| A feed with a 4-day gap (funding, 7-day mean) | no failure, 10 days counted (the 4 empty days and the 6 whose 7 days reach one); fails on the old check |
| A component giving no value on a day whose inputs are all there | still a failure (nothing else loosened) |
| The 14 built components that read a feed file, 36 settings, every coin (before and after) | the 11 whose inputs have no gaps: the same days checked, the same result; funding (2 coins failing before) and Binance's taker volume (3 coins) now pass, their gap days counted (615 and 1,970) |
| The funding run's build `FundingRateDeviationComponent`, its last attempt (attempt 3) re-checked | **passes**: the warm-up, engine and hand checks, and on real data the only days without a value are exactly the gap days (OCEANUSD 524, STORJUSD 91), 0 others |
| `test_built_components.py` and the new tests | 187 passed |
| The components step's tests; the bot suite | 18 passed; 2,038 passed, 8 skipped, 0 failed |

**Found on the way (not changed: not a gap, so not this rule).** Three built components fail the real-data check
today, before and after, with every input there: `PerpBuyShareComponent` and `LiquidationShareComponent` (22 coins at
their defaults: days when a coin's perpetual traded nothing, so the share is 0/0, e.g. ALGOUSD 2022-09-03) and
`OpenInterestChangeComponent` (CFXUSD, PAXGUSD: 2 days each). A rebuild of any of them would fail this check. Whether a
measure that is undefined on a real day (no trade at all) may give no value is a decision for the operator, not this fix.

## The detail
- `trading-bot/tests/component_harness.py`: `real_data_bars(cls, params)` gives, per coin, the days once warm, the days
  with an input missing, and the days without a value whose inputs are all there; `check_real_data` fails only on the
  last and reports the others (`counts`); the components step's call (`--real-data`) prints one line per settings: days
  checked, days with an input missing.
- An input: a feed stored in a file that the component declares (`consumes_feeds`; the other coins' family apart, which
  `real_data` already starts where another coin always has a close). "The rows it reads": its warm-up length
  (`get_required_periods()`), an upper bound (funding at period 1 warms up on 2 rows, so one more day after a gap is
  counted).
- Tests: `tests/test_harness_input_gaps.py` (3). Proof: `runs/c1221_harness_gaps/real_data_before_after.py`, `.json`.
