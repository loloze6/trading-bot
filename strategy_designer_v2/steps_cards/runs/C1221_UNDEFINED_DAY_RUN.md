# C1221: a measure undefined on a real day (topic 81, option A; branch `c1221-undefined-day`)

## State
2026-12-21 10:25 UTC: done. One commit on `c1221-undefined-day` (from the working branch `55270952bdd`, which holds
`2f8c9a6fe52`), pushed, nothing merged. For the designer's review, then his merge.

## For the operator
**What went wrong.** Three components measure a share of a day's activity on the coin's perpetual (the buying share,
the liquidated share) or its change in open interest. On days when the perpetual traded nothing (0 / 0), or no position
was open, the measure has no meaning. The components already gave no value there, so the bot already held and counted
the bar (topic 77's path), but the components' check called it a defect, so a rebuild of any of them failed.

**The rule (your option A), in one line.** A measure undefined because the activity it is measured against was zero
gives no value; the component says why ("zero activity"), the bot holds and counts that bar, and the check allows a
missing value only there.

**The proof.**
| Check | Result |
|---|---|
| A day with no trade and no open position (tests) | the three components give no value and say "zero activity"; the check passes and counts it; on the code before, the check fails (1, 1 and 2 bars) |
| A missing value with another reason, all inputs there | still a failure (nothing else loosened) |
| The 14 built components that read a feed file, 36 settings, every coin | **68 coin failures before, 0 now**; the bars checked unchanged on every setting |
| The bars allowed for zero activity, recounted from the data alone | equal on every coin, every setting: the buying and liquidated shares 1,352 bars on 22 coins at one day (1,161 at 3 days, 1,124 at 14), the open interest change 5 or 6 bars on 2 coins (CFXUSD, PAXGUSD) |
| Every other component | 0 bars for zero activity, the same result as before |
| Same files (code before and after): v8's 15 strategies, funding 1d and 1h, the other coins, lending, yields | 20 of 20 |
| Built components' checks, the new tests; the components step; the bot suite | 190 passed; 18 passed; 2,041 passed, 0 failed |

**The risk.** None in a result: the components' values are unchanged (they already gave no value on those days); only
the reason they give is new. Those days are not rare on thin perpetuals: 1,352 of 73,635 component-days (1.8 %), most
on a few coins whose perpetual often trades nothing.

## The detail
- `strategies/strategy_base.py`: `ZERO_ACTIVITY`, the reason, defined once with the rule (in `nan_policy`'s note).
- `strategies/strategy_components.py`: `PerpBuyShareComponent`, `LiquidationShareComponent`, `TakerBuyShareComponent`
  (a share with a zero denominator) and `OpenInterestChangeComponent` (the log change with a zero level on either day)
  give the reason; a missing input keeps its own reason. Their values are unchanged.
- `tests/component_harness.py`: `real_data_bars` counts the bars without a value whose component gave `ZERO_ACTIVITY`
  (inputs all there) apart; `check_real_data` allows them; the build prints the count.
- The open interest change's "zero activity" covers a zero level on either day (no position open): the log of the ratio
  is undefined when either is zero, the denominator (the earlier day) or the numerator (the later day). Said so to the
  designer, in case he wants the literal "denominator" only (then the later-day case would fail the check).
- Components' rule 4 (`components/card.md`) now names the case. Decision recorded in topic 81.
- Tests: `tests/test_undefined_day.py` (3). Proofs: `runs/c1221_undefined_day/real_data_zero_activity.py`, `.json`;
  `proof_feeds_v8.json` (run with `runs/c1220_mechanism/proof_rerun.py`).
