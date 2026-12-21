# Topic 77: a transform without its history gives a value, not a refusal

Status: closed (2026-12-20: built, branch `c1220-mechanism`; record `runs/C1220_MECHANISM_RUN.md`)  
Where: the bot's transforms (`trading-bot/strategies/registry.py`); step 4's results  
Opened: 2026-12-18, by session C of the night (the designer's request), from the lending-rate run's 0 trades

## Question
**When a transform has fewer past values than it needs, should the strategy read a value at all?**

## Seen
| Date | Fact | File |
|---|---|---|
| 2026-12-18 | `standardise` with fewer past values than its `min_periods` returns **0.0**: a value, not a refusal. In a veto "below 10" that 0 fired on 122 of 122 bars (run `n1218_lending_rate_run`, 133-01: 0 trades in every window); in "at or above 10" it never fired (133-02) | `runs/NIGHT_20261218_DATA_MECHANISM_RUN.md`, "The lending-rate run's two faults" |
| 2026-12-18 | The cause that night (a veto's transforms not counted in the detector's history) is fixed (commit `f047643c781`); over 1,795 configs with a detector on disk, 2 had a shorter history than their veto needed (`proof_veto_lookback.json`) | same |
| 2026-12-18 | The other history transforms run on whatever history they have: `zscore` and `ratio_to_mean` return 0.0 on a flat or one-value history, `percentile` and `ema` read a shorter history than meant; only `vol_target` refuses (it raises) | `trading-bot/strategies/registry.py` |

## Why it matters
A short history gives a plausible number (0, or a value over fewer bars), so a wrong result looks like a strategy's
behaviour (no trades, always in position) and is judged as one.

## Options
| Option | Gain | Risk |
|---|---|---|
| A transform without its history returns "no value" (NaN): the forecast is empty and the bot holds, as for a missing feed value (the rule that exists, `metrics.json` counts it) | one rule for every transform; the count shows it | warm-up bars that read 0 today read "no value": results change where a config relied on it |
| It raises, as `vol_target` does | loud | a window that starts early fails instead of warming up |
| Keep 0.0 and mark it (a count in `metrics.json`) | no result changes | the wrong value stays in the result |

Recommended: "no value" (NaN) with its count, the rule the engine already applies to a missing value. Not built tonight.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-20 | A transform or component that lacks its history gives no value (NaN), never 0: the strategy opens nothing new on that bar (the bot holds, as during the warm-up) and the bar is counted in `metrics.json` "nan_forecast". One rule for every transform and component; the regime detector's readiness includes its vetoes' history, so the warm-up covers it | the operator ("ok"), relayed by the designer | "0 gives wrong decisions silently; no value gives no decision, visibly" | raising (a window that starts early would fail instead of warming up); keeping 0 and marking it (the wrong value stays in the result) |

## Status and next
Closed: built on `c1220-mechanism` (where the rule sits: `registry.apply_transform_pipeline`, the strategy engine's
not-ready component, `MainStrategy.generate_signals` after the strategy has been ready once, the regime detector's
vetoes, rules and scores). Proof in `runs/C1220_MECHANISM_RUN.md`: the same files for v8's 15 strategies and 10
sampled plans; the one config whose result was made on silent zeros (night6 031-02.b1.b2.b2) changes.
