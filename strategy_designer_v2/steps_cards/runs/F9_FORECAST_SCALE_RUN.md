# F9: the forecast scale of 074-01 and 092-01 (run, 2026-12-07)

Next steps F9 (`../topics/NEXT_STEPS.md`), dispatched by the operator on 2026-12-07. An analysis: no shared code changed,
no ledger, the sealed holdout not opened. Scripts and numbers: `f9_forecast_scale/` (`rerun.py`, `measure.py`,
`measure.json`).

## Purpose (written before the measures)
Every v8 strategy puts each component on the forecast scale with `standardise` at target 10 (cap 20), so that its
forecast averages 10 on the bars it speaks (`common/forecast.md`, `common/sizing.md`). Two do not:
074-01.b1.d2 (run-break-fade-steep-slide, 1d) and 092-01.e1.e1.e1 (long-run-pause-continues, 4h). Why, and should they?

## Expected outcomes (written before the measures)
- A. **A defect**: the lower target makes the forecast near 0, or always at the cap; their part of the portfolio's
  risk is far from their weight's. Then: set them to the standard.
- B. **A legitimate design**: the lower target brings the forecast back to about 10 on the bars it speaks, like the 13
  others. Then: the standard's mechanism has a gap, fixed by one rule for every strategy, not for these two.
- C. **A choice the standard does not allow**: a number picked by hand, outside the written rule. Then: the rule must
  say what to do in that case.
