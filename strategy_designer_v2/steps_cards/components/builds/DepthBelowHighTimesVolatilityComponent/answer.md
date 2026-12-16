# DepthBelowHighTimesVolatilityComponent: v8_risingcalmshort_run | 101-02.g1.b1.g1_percent-slip-with-swings_1d | DepthBelowHighTimesVolatilityComponent

## attempt 1

answer: built
class: DepthBelowHighTimesVolatilityComponent
settings: {"period": 20, "vol_period": 30}
reason: No component multiplies the close's percent depth below its closing high by the one-bar return std. `YouthWeightedDepthBelowHighComponent` and `LegFallSpeedInUsualMovesComponent` divide that depth by s. `CloseLocationTimesVolatilityComponent` and `VolatilityWeightedFallComponent` multiply s by a bar location or a one-bar fall, not by the depth. No config step multiplies two components, so one new class computes the product.

table: Directional components
row: | `DepthBelowHighTimesVolatilityComponent` | `period` (20), `vol_period` (30) | max(0, H − close[t]) / H x 100 x s. H = the highest of close[t-`period`+1 .. t], bar t included. s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t, bar t's included | 0 and up, below 100 x s, never negative; grows with a fall. It is 0 with the close at its `period`-bar closing high. It grows linearly with the percent depth below that high and with the recent one-bar swing s | graded | percent of the high x fraction of price (std of one-bar simple returns) | max(`period`, `vol_period` + 1) (31) | closes only (last max(`period`, `vol_period` + 1) rows). A NaN close among them gives NaN. A close not above 0 among the return bases, or an H not above 0, gives NaN (never on real bars). s = 0 (a flat return window, never on real bars) gives 0. These settings raise when the component is built: `period` not an integer >= 2, `vol_period` not an integer >= 2 | stateless. Equals −`DistanceFromHighComponent` (`period`, `source` "close", `exclude_current` 0, `form` "percent") x the ddof-1 std of the last `vol_period` one-bar returns. Not `YouthWeightedDepthBelowHighComponent` or `LegFallSpeedInUsualMovesComponent`, which divide the depth by s: here a slip in a volatile market reads larger. Continuous in the closes. It jumps only when the high leaves the window and an older-in-window close becomes H. On 1d bars the defaults give the percent slip under the 20-day closing high times the 30-day daily swing. One-sided. No `scaling_factor`: scale it with transforms |

```python class
class DepthBelowHighTimesVolatilityComponent(SubStrategyComponent):
    """
    The close's percent depth below its recent closing high, times the recent one-bar return swing:

        H = max(close[t-period+1 .. t])                     (bar t included)
        D = max(0, H - close[t]) / H x 100
        r[j] = close[j] / close[j-1] - 1, j = t-vol_period+1 .. t   (bar t's return included)
        s = std (ddof 1) of those vol_period returns
        raw_value = D x s

    Range and sign: 0 and up, below 100 x s, never negative. It is 0 with the close at its period-bar closing
    high, and it grows with the percent slip below that high and with the recent daily swing. It grows with a
    fall.
    Warm-up: max(period, vol_period + 1) rows, bar t included.
    NaN: a NaN close among the last max(period, vol_period + 1) rows gives NaN. A close not above 0 among the
    return bases, or an H not above 0, gives NaN (never on real bars). s = 0 (a flat return window, never on
    real bars) gives 0.
    Building the component raises for a period or vol_period that is not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, vol_period + 1) rows of data,
    the last row being bar t; every close used is known at bar t's close.
    """

    def __init__(self, name="DepthBelowHighTimesVolatility", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 20)
        vp = self.parameters.get("vol_period", 30)
        for label, v in (("period", p), ("vol_period", vp)):
            if isinstance(v, bool) or not isinstance(v, (int, np.integer, float)) or int(v) != v or int(v) < 2:
                raise ValueError(
                    f"DepthBelowHighTimesVolatilityComponent: {label} must be an integer >= 2, got {v!r}")
        self.period = int(p)
        self.vol_period = int(vp)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-need:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        H = float(np.max(c[-self.period:]))
        bases = c[-(self.vol_period + 1):-1]
        if not H > 0 or (bases <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = c[-self.vol_period:] / bases - 1.0
        s = float(np.std(rets, ddof=1))
        depth = max(0.0, H - float(c[-1])) / H * 100.0
        self._raw_value = float(depth * s)
        self.confidence = 1.0
        self.debug_info = {"high": H, "depth_pct": depth, "std": s}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.vol_period + 1)
```

```python hand
def hand(df, params):
    import math
    n = int(params.get("period", 20))
    vp = int(params.get("vol_period", 30))
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1
    need = max(n, vp + 1)
    for k in range(need):
        x = cl[t - k]
        if x != x:
            return float("nan")
    # highest close of bars t-n+1 .. t
    H = cl[t]
    for k in range(n):
        if cl[t - k] > H:
            H = cl[t - k]
    if not H > 0:
        return float("nan")
    # one-bar returns j = t-vp+1 .. t
    rets = []
    for k in range(vp):
        j = t - k
        prev = cl[j - 1]
        if not prev > 0:
            return float("nan")
        rets.append(cl[j] / prev - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for r in rets:
        var = var + (r - m) * (r - m)
    s = math.sqrt(var / (len(rets) - 1))
    depth = H - cl[t]
    if depth < 0:
        depth = 0.0
    return depth / H * 100.0 * s
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the close's percent depth below its 20-bar closing high times the 30-bar std of one-bar returns"}

checks:
DepthBelowHighTimesVolatilityComponent: every check passed
the bot's suite: = 1843 passed, 16 skipped, 76 deselected, 97237 warnings in 435.51s (0:07:15) ==
