# VolatilityMedianAgeComponent: B23 (the regime's agitation, common/regime.md) | no run wish | VolatilityMedianAgeComponent

Built on the designer's order (B23, operator's go 2026-11-29), not from a run's wish: no model call (0 USD); the class,
its catalogue row and its spec written by hand, then the step's standard checks run unchanged. Under the standing go
(2026-11-17): added on the working branch; merging into master stays the operator's go.

answer: built
class: VolatilityMedianAgeComponent
settings: {"vol_period": 90, "lookback_period": 365, "max_bars": 20}
reason: the regime's agitation is "the 90-day swing above (or at-or-under) its past year's median for 20 days in a
row"; no class gives the age of that side. `VolatilityPercentileRegimeComponent` gives the rank but not how long it has
held, and its smoothing keeps a state across bars. The twin of `MovingAverageAgeComponent`: appended, no class changed.
table: Regime measures (row after `MovingAverageAgeComponent`)

checks:
- `tests/component_harness.py tests/built_components/VolatilityMedianAgeComponent.py --real-data --catalogue ...`:
  VolatilityMedianAgeComponent: every check passed (warm-up, hand computation on two settings, real data on every
  cached coin, the engine and the validator, the catalogue: 146 classes).
- The bot's suite (from trading-bot/): 1694 passed, 16 skipped, 75 deselected (before: 1692 passed; the 2 new tests are
  this spec's).
- Against the shared calculation (`common/regime.py`, `agitation_age`), bar by bar, on BTC, ETH, ADA daily
  (`runs/b23_build/proof_component.py`): 4,313, 3,650 and 2,508 bars compared, 0 differ.
