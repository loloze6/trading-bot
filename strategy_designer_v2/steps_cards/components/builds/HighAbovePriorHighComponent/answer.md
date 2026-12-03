# HighAbovePriorHighComponent: night20261203_r02_run | 096-03_range-top-rejection-decline_1d | PriorHighProbeComponent

## attempt 1

answer: built
class: HighAbovePriorHighComponent
settings: {"period": 30}
reason: No component measures bar t's own high against the prior highest high: `DistanceFromHighComponent`, `VolatilityScaledDistanceFromHighComponent` and `BreakoutInMeanRangesComponent` all measure the close, not the intraday high, against that level. A new class computes this signed percent probe of high[t] beyond max(high[t-`period`] .. high[t-1]).

table: Regime measures
row: | `HighAbovePriorHighComponent` | `period` (30) | (high[t] − H) / H x 100, H = max(high[t-`period`] .. high[t-1]), bar t excluded from the level | −100 and up, unbounded above, signed. It is 0 when the day's high exactly reaches the prior high, positive and growing linearly as the intraday push goes further above it, and negative below it | regime measure | percent of the prior high | `period` + 1 (31) | high only (bars t-`period` .. t). A NaN high among them gives NaN. An H not above 0 gives NaN (never on real bars). These settings raise when the component is built: `period` < 1 | stateless; graded and continuous in the highs. Bar t's own high cannot raise the level. Not `DistanceFromHighComponent` (`source` "high", `exclude_current` 1), which measures close[t] from the same level: this measures the intraday probe, and together the two give "pushed above, closed back below". No `scaling_factor`: scale it with transforms |

```python class
class HighAbovePriorHighComponent(SubStrategyComponent):
    """
    The bar's own high against the highest high of the bars before it, on every bar:

        H = max(high[t - period] .. high[t - 1])          (bar t excluded)
        raw_value = (high[t] - H) / H x 100

    Range & sign: -100 and up, unbounded above, signed. It is 0 when high[t] exactly reaches the prior high,
    positive and growing linearly as the intraday push goes further above it, and negative below it.
    Graded and continuous in the highs. Units: percent of the prior high.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN high among bars t-period .. t gives NaN; an H not above 0 gives NaN (never on real bars).
    A missing `high` column raises. Building the component raises for a period below 1.

    WHY THIS CANNOT LEAK: it reads only the `high` column of the last period + 1 rows of data, bar t (the last
    row) included; bar t's high is known at its close, and no later row is read.
    """

    def __init__(self, name="HighAbovePriorHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        if isinstance(p, bool):
            raise ValueError(f"HighAbovePriorHighComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"HighAbovePriorHighComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"HighAbovePriorHighComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float).to_numpy()
        window = high[-(self.period + 1):-1]
        h_t = float(high[-1])
        if np.isnan(window).any() or np.isnan(h_t):
            self._raw_value = float("nan")
        else:
            level = float(np.max(window))
            if not level > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float((h_t - level) / level * 100.0)
        self.confidence = 1.0
        self.debug_info = {'high_t': h_t, 'prior_high': float(np.max(window)) if not np.isnan(window).any() else float("nan")}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 30))
    highs = [float(x) for x in list(df["high"])]
    t = len(highs) - 1
    h_t = highs[t]
    if h_t != h_t:
        return float("nan")
    level = None
    for k in range(1, n + 1):
        x = highs[t - k]
        if x != x:
            return float("nan")
        if level is None or x > level:
            level = x
    if not level > 0:
        return float("nan")
    return (h_t - level) / level * 100.0
```

classing: {"information": "price", "reading": "break", "source_of_return": "by sign", "direction": 1, "signal_form": "breakout", "method": "one rule", "why": "the percent distance of bar t's high above (or below) the highest high of the prior period bars"}

checks:
HighAbovePriorHighComponent: every check passed
the bot's suite: = 1695 passed, 16 skipped, 75 deselected, 95636 warnings in 152.93s (0:02:32) ==
