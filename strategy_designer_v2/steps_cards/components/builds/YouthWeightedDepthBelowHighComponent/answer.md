# YouthWeightedDepthBelowHighComponent: night20261210_c2b_run | 122-01_young-deep-fall-rebound_1d | YoungLegDepthInUsualMovesComponent

## attempt 1

answer: built
class: YouthWeightedDepthBelowHighComponent
settings: {"period": 20, "max_bars": 20, "vol_period": 30}
reason: No catalogued class computes this. `VolatilityScaledDistanceFromHighComponent` gives the depth below the closing high in usual moves, and `BarsSinceHighComponent` dates a different high (one that beats the prior `lookback` closes, as a step-down count). Nothing multiplies the depth by the youth of the window's own highest close, so one new class computes it.

table: Directional components
row: | `YouthWeightedDepthBelowHighComponent` | `period` (20), `max_bars` (20), `vol_period` (30) | max(0, H − close[t]) / H / s x max(0, `max_bars` − k) / `max_bars`. H = the highest of close[t-`period`+1 .. t], bar t included. k = t − j, where j is the bar of H (the most recent one on a tie). s = std (ddof 1) of the `vol_period` one-bar returns close[i] / close[i-1] − 1, i = t-`vol_period`+1 .. t, bar t's included. 0 when s = 0 | 0 and up, unbounded above, never negative; grows with a fall. It is 0 with the close at its `period`-bar closing high, and 0 when the high is `max_bars` bars old or older. It grows as the close sinks below the high in usual one-bar moves and as the high is more recent. The youth weight runs from 0 to 1 and is 1 on the high's own bar | graded | usual one-bar moves x youth weight (0 to 1) | max(`period`, `vol_period` + 1) (31) | closes only (last max(`period`, `vol_period` + 1) rows). A NaN close among them gives NaN. A close not above 0 there gives NaN, and so does an H not above 0 (never on real bars). s = 0 (a flat return window, never on real bars) gives 0. These settings raise when the component is built: `period` < 2, `max_bars` < 1, `vol_period` < 2 | stateless. The depth factor is −`VolatilityScaledDistanceFromHighComponent` (`period`, `vol_period`, `source` "close", `exclude_current` 0, `base` "level"). The youth factor is max(0, `max_bars` − k) / `max_bars`. With `max_bars` >= `period` the weight never reaches 0, because k <= `period` − 1. The value is continuous in close[t] (0 where the close regains H). It steps as the high ages by one bar each bar, and it jumps when the high leaves the window and an older-in-window close becomes H. One-sided, a deep-fall-from-a-recent-high reading. No `scaling_factor`: scale it with transforms |

```python class
class YouthWeightedDepthBelowHighComponent(SubStrategyComponent):
    """
    Depth of the close below its recent closing high, in usual one-bar moves, weighted by how young that high is:

        H = max(close[t-period+1 .. t])                       (bar t included)
        j = the bar of H (the most recent one on a tie), k = t - j
        s = std (ddof 1) of r[i] = close[i] / close[i-1] - 1, i = t-vol_period+1 .. t (bar t's return included)
        raw_value = max(0, H - close[t]) / H / s * max(0, max_bars - k) / max_bars
        (0 when s = 0)

    Range: 0 and up, unbounded above, never negative. It grows with a fall: 0 with the close at its period-bar
    closing high, 0 when the high is max_bars bars old or older. It grows as the close sinks below the high in usual
    moves and as the high is more recent (weight 1 on the high's own bar).
    Warm-up: max(period, vol_period + 1) rows, bar t included.
    NaN: a NaN close among the rows read gives NaN, and so does a close not above 0 there or an H not above 0
    (never on real bars). s = 0 (a flat return window, never on real bars) gives 0.
    Building the component raises for period < 2, max_bars < 1, vol_period < 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, vol_period + 1) rows of data,
    the last being bar t; no later row exists in data.
    """

    def __init__(self, name="YouthWeightedDepthBelowHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        self.max_bars = int(self.parameters.get("max_bars", 20))
        self.vol_period = int(self.parameters.get("vol_period", 30))
        if self.period < 2:
            raise ValueError(f"YouthWeightedDepthBelowHighComponent: period must be >= 2, got {self.period}")
        if self.max_bars < 1:
            raise ValueError(f"YouthWeightedDepthBelowHighComponent: max_bars must be >= 1, got {self.max_bars}")
        if self.vol_period < 2:
            raise ValueError(f"YouthWeightedDepthBelowHighComponent: vol_period must be >= 2, got {self.vol_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        win = c[-self.period:]
        rev = win[::-1]
        k = int(np.argmax(rev))
        H = float(rev[k])
        if not H > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[-(self.vol_period + 1):]
        rets = r[1:] / r[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        depth = max(0.0, H - float(c[-1])) / H
        youth = max(0, self.max_bars - k) / float(self.max_bars)
        if s == 0:
            val = 0.0
        else:
            val = depth / s * youth
        self._raw_value = float(val)
        self.confidence = 1.0
        self.debug_info = {"high": H, "bars_since_high": k, "std": s, "depth": depth, "youth": youth}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.vol_period + 1)
```

```python hand
def hand(df, params):
    import math
    period = int(params.get("period", 20))
    max_bars = int(params.get("max_bars", 20))
    vol_period = int(params.get("vol_period", 30))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(period, vol_period + 1)
    rows = c[t - need + 1:]
    for x in rows:
        if x != x or not x > 0:
            return float("nan")
    # highest close of bars t-period+1 .. t, most recent on a tie
    H = None
    j = None
    for i in range(t - period + 1, t + 1):
        if H is None or c[i] >= H:
            H = c[i]
            j = i
    if not H > 0:
        return float("nan")
    k = t - j
    rets = []
    for i in range(t - vol_period + 1, t + 1):
        rets.append(c[i] / c[i - 1] - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var = var + (x - m) ** 2
    s = math.sqrt(var / (len(rets) - 1))
    if s == 0:
        return 0.0
    depth = max(0.0, H - c[t]) / H
    youth = max(0, max_bars - k) / float(max_bars)
    return depth / s * youth
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "depth of the close below its period-bar closing high in usual one-bar moves, times the youth of that high (1 on its bar, 0 at max_bars bars old)"}

checks:
YouthWeightedDepthBelowHighComponent: every check passed
the bot's suite: = 1831 passed, 16 skipped, 75 deselected, 97237 warnings in 440.62s (0:07:20) ==
