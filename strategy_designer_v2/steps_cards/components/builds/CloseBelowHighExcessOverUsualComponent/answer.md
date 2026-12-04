# CloseBelowHighExcessOverUsualComponent: loop20261203b_r10_run | 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d | WideLowCloseExcessOverUsualComponent

## attempt 1

answer: built
class: CloseBelowHighExcessOverUsualComponent
settings: {"base_period": 20, "usual_period": 60}
reason: The day's high-to-close distance in mean bar ranges, P(t), already exists: it is `BreakoutInMeanRangesComponent` with `period` 1, `high_current` 1, `side` "below", `source` "high" and `extreme` "high". No component and no config step divides P(t) by the mean of its own previous 60 values and then subtracts 1. `ratio_to_mean` is a pipeline step and does not give this exact window that excludes bar t, and no step adds a constant. So one new class computes this excess over its usual level.

table: Directional components
row: | `CloseBelowHighExcessOverUsualComponent` | `base_period` (20), `usual_period` (60) | P(t) / mean(P(t-`usual_period`) .. P(t-1)) − 1, where P(i) = (high[i] − close[i]) / mean(high[j] − low[j], j = i-`base_period`+1 .. i), bar i included in its base; P(i) = 0.0 when that mean is 0 | −1 and up, unbounded above, signed. It is 0 when today's high-to-close distance (in mean bar ranges) equals its usual level over the prior `usual_period` bars. It is positive and grows as the day closes further under a wide high, and it is −1 when the close is at the high | graded | dimensionless (ratio of P to its prior mean, minus 1) | `usual_period` + `base_period` (80) | high, low (last `usual_period` + `base_period` rows), close (last `usual_period` + 1 rows). A NaN in any value read gives NaN. A prior mean of P not above 0 gives NaN (60 days all closing at their highs, never on real bars). A zero mean bar range gives P = 0.0 (never on real bars). These settings raise when the component is built: `base_period` not an integer >= 1, `usual_period` not an integer >= 1 | stateless. P is `BreakoutInMeanRangesComponent` (`period` 1, `base_period`, `side` "below", `high_current` 1, `source` "high", `extreme` "high"). The usual level excludes bar t, so today's reading cannot raise its own base. Continuous in the prices. Ignores the open and the volume. On 1d bars the defaults give today's close-under-high distance in 20-day mean daily ranges, against its mean over the prior 60 days, minus 1. No `scaling_factor`: scale it with transforms |

```python class
class CloseBelowHighExcessOverUsualComponent(SubStrategyComponent):
    """
    The day's distance from high to close, in mean bar ranges, against its own usual level:

        B(i) = mean(high[j] - low[j], j = i-base_period+1 .. i)      (bar i included)
        P(i) = (high[i] - close[i]) / B(i)                            (0.0 when B(i) = 0)
        raw_value = P(t) / mean(P(t-usual_period) .. P(t-1)) - 1      (bar t excluded from the usual level)

    Range: -1 and up, unbounded above, signed. 0 when P(t) equals its prior mean. Positive and growing as the
    close sits further under a wide high. -1 with the close at the high.
    Warm-up: usual_period + base_period rows, bar t included.

    NaN: a NaN high, low or close among the rows read gives NaN. A prior mean of P not above 0 gives NaN (never on
    real bars). A zero mean range gives P = 0.0 (never on real bars).
    Building raises for base_period or usual_period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the high and low of the last usual_period + base_period rows and the close
    of the last usual_period + 1 rows, all up to and including bar t (the last row of data).
    """

    def __init__(self, name="CloseBelowHighExcess", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_ge1(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"CloseBelowHighExcessOverUsualComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"CloseBelowHighExcessOverUsualComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"CloseBelowHighExcessOverUsualComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.base_period = _int_ge1("base_period", 20)
        self.usual_period = _int_ge1("usual_period", 60)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        bp = self.base_period
        up = self.usual_period
        h = data['high'].astype(float).to_numpy()[-n:]
        l = data['low'].astype(float).to_numpy()[-n:]
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(h).any() or np.isnan(l).any() or np.isnan(c[bp - 1:]).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = h - l
        p = np.empty(up + 1)
        for m, k in enumerate(range(bp - 1, n)):
            b = float(np.mean(r[k - bp + 1:k + 1]))
            p[m] = (h[k] - c[k]) / b if b != 0 else 0.0
        usual = float(np.mean(p[:up]))
        if not usual > 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(p[up] / usual - 1.0)
        self.confidence = 1.0
        self.debug_info = {'p_today': float(p[up]), 'p_usual': usual}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.usual_period + self.base_period
```

```python hand
def hand(df, params):
    bp = int(params.get("base_period", 20))
    up = int(params.get("usual_period", 60))
    hi = [float(x) for x in list(df["high"])]
    lo = [float(x) for x in list(df["low"])]
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1

    def p_at(i):
        total = 0.0
        for j in range(i - bp + 1, i + 1):
            if hi[j] != hi[j] or lo[j] != lo[j]:
                return float("nan")
            total = total + (hi[j] - lo[j])
        mean_range = total / bp
        if cl[i] != cl[i]:
            return float("nan")
        if mean_range == 0:
            return 0.0
        return (hi[i] - cl[i]) / mean_range

    today = p_at(t)
    if today != today:
        return float("nan")
    s = 0.0
    for i in range(t - up, t):
        v = p_at(i)
        if v != v:
            return float("nan")
        s = s + v
    usual = s / up
    if not usual > 0:
        return float("nan")
    return today / usual - 1.0
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "the day's high-to-close distance in 20-bar mean ranges, divided by its mean over the prior 60 bars, minus 1"}

checks:
CloseBelowHighExcessOverUsualComponent: every check passed
the bot's suite: = 1705 passed, 16 skipped, 75 deselected, 95636 warnings in 176.63s (0:02:56) ==
