# EfficiencyWeightedReturnComponent: night20261208_r02_run | 114-01_smooth-rise-keeps-rising_1d | smooth-rise return

## attempt 1

answer: built
class: EfficiencyWeightedReturnComponent
settings: {"period": 28}
reason: No catalogue component gives the period-bar return times the raw Kaufman efficiency ratio. `ChoppinessWeightedScaledReversalComponent` weights a volatility-scaled reversal by 1 − ER, `EfficiencyRatioRegimeComponent` is the ER alone and smoothed, and no config step multiplies two components. One new class therefore computes this measure.

table: Directional components
row: | `EfficiencyWeightedReturnComponent` | `period` (28) | R x ER. R = close[t] / close[t-`period`] − 1. ER = abs(close[t] − close[t-`period`]) / sum of abs(close[j] − close[j-1]) over j = t-`period`+1 .. t; ER = 0 when that sum is 0. Equals sign(R) x abs(R) x ER | −1 and up, unbounded above, signed like the `period`-bar return. Its size is at most abs(R): equal to abs(R) for a straight-line path, near 0 for a choppy path, 0 for a flat move. It grows with the move and with its smoothness | graded | simple return (fraction, not percent) x efficiency ratio (0 to 1) | `period` + 1 (29) | closes only (last `period` + 1 rows). A NaN close among them gives NaN. A close[t-`period`] not above 0 gives NaN (never on real bars). A zero path sum gives 0.0, because the move is then 0 too. These settings raise when the component is built: `period` not an integer >= 1 | stateless; continuous in the closes. ER is the raw, unsmoothed Kaufman ratio, not `EfficiencyRatioRegimeComponent`. The weight is the factor that `ChoppinessWeightedScaledReversalComponent` turns into 1 − ER. On 1d bars the default gives the 28-day return weighted by how straight its path was. `negate` gives the fade reading. No `scaling_factor`: scale it with transforms |

```python class
class EfficiencyWeightedReturnComponent(SubStrategyComponent):
    """
    The period-bar return weighted by how straight its path was, on every bar:

        R  = close[t] / close[t - period] - 1
        ER = abs(close[t] - close[t - period]) / sum(abs(close[j] - close[j - 1]), j = t - period + 1 .. t)
             (ER = 0 when that sum is 0)
        raw_value = R x ER

    Range and sign: -1 and up, unbounded above, signed like the period-bar return. Its size is at most abs(R):
    equal to it for a straight-line path, near 0 for a choppy one, and 0 for a flat move. Units: simple return
    (fraction) x efficiency ratio (0 to 1). Graded and continuous in the closes.
    Warm-up: period + 1 rows, bar t included.

    NaN: a NaN close among the last period + 1 rows gives NaN. A close[t - period] not above 0 gives NaN (never
    seen on real bars). A path sum of 0 gives 0.0, because the net move is then 0 too.
    Building the component raises for a period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bar t (the last
    row) included. A bar's close is known at that bar's close.
    """

    def __init__(self, name="EfficiencyWeightedReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 28)
        if isinstance(p, bool):
            raise ValueError(f"EfficiencyWeightedReturnComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"EfficiencyWeightedReturnComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"EfficiencyWeightedReturnComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()[-(self.period + 1):]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        base = c[0]
        last = c[-1]
        if not base > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = last / base - 1.0
        path = float(np.sum(np.abs(np.diff(c))))
        er = abs(last - base) / path if path > 0 else 0.0
        self._raw_value = float(r * er)
        self.confidence = 1.0
        self.debug_info = {"return": float(r), "efficiency_ratio": float(er), "path": path}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 28))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    window = c[t - n:t + 1]
    for x in window:
        if x != x:
            return float("nan")
    start = c[t - n]
    end = c[t]
    if not start > 0:
        return float("nan")
    ret = end / start - 1.0
    path = 0.0
    for j in range(t - n + 1, t + 1):
        path = path + abs(c[j] - c[j - 1])
    if path > 0:
        er = abs(end - start) / path
    else:
        er = 0.0
    return ret * er
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the period-bar simple return times the raw Kaufman efficiency ratio of the same window: a rise counted by its size and its smoothness"}

checks:
EfficiencyWeightedReturnComponent: every check passed
the bot's suite: = 1826 passed, 16 skipped, 75 deselected, 97237 warnings in 404.82s (0:06:44) ==
