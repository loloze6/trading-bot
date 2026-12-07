# RangeInUsualMovesTimesHighProximityComponent: loop20261206_r03_run | 103-02.d2.b1_wide-day-near-high-more-coins_1d | RangeInUsualMovesNearHighComponent

## attempt 1

answer: built
class: RangeInUsualMovesTimesHighProximityComponent
settings: {"vol_period": 20, "period": 20}
reason: No component computes this product. It is `RangeInReturnStdComponent` (`period` 1, `vol_period` 20) times `DistanceFromHighComponent` (`period` 20, `source` "close", `exclude_current` 0, `form` "proximity"), and no config step multiplies two components, so one new class computes it.

table: Hedges and filters
row: | `RangeInUsualMovesTimesHighProximityComponent` | `vol_period` (20), `period` (20) | (high[t] − low[t]) / close[t] / s x 1 / (1 + D). s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t, bar t's included. D = (H − close[t]) / H x 100, H = the highest of the last `period` closes, bar t included. 0.0 when s = 0 | 0 and up, unbounded above, never negative on real bars; no direction. It is 0 for a zero-range bar. It grows with the day's range in usual one-bar moves and as the close nears its `period`-bar closing high. The proximity weight is above 0 and up to 1, and it is 1 at the high | graded | usual one-bar moves x proximity (0 to 1) | max(`vol_period` + 1, `period`) (21) | high, low of bar t; closes (last max(`vol_period` + 1, `period`) rows). A NaN in any value read gives NaN. A close not above 0 among the return bases or at bar t, or an H not above 0, gives NaN (never on real bars). s = 0 (a flat return window, never on real bars) gives 0.0. These settings raise when the component is built: `vol_period` < 2, `period` < 1 | stateless. Equals `RangeInReturnStdComponent` (`vol_period`, `period` 1) x `DistanceFromHighComponent` (`period`, `source` "close", `exclude_current` 0, `form` "proximity", `power` 1). No config step multiplies two components, hence the class. It is continuous in the highs, lows and closes, and it ignores the open and the volume. On 1d bars the defaults give the day's range in usual 20-day daily moves, weighted by the close's nearness to its 20-day closing high. No `scaling_factor`: scale it with transforms |

```python class
class RangeInUsualMovesTimesHighProximityComponent(SubStrategyComponent):
    """
    The day's range in usual one-bar moves, weighted by the close's nearness to its recent closing high:

        s  = std (ddof 1) of r[j] = close[j] / close[j-1] - 1, j = t-vol_period+1 .. t   (bar t's return included)
        H  = max(close[t-period+1 .. t])                                                 (bar t included)
        D  = (H - close[t]) / H x 100
        raw_value = (high[t] - low[t]) / close[t] / s x 1 / (1 + D)
        raw_value = 0.0 when s = 0 (a flat return window, never on real bars)

    Range & sign: 0 and up, unbounded above, never negative on real bars, no direction. The proximity weight
    1 / (1 + D) is above 0 and up to 1, and it is 1 when close[t] is the window's highest close.
    Graded: it grows continuously with the day's range in usual moves and as the close nears H.
    Warm-up: max(vol_period + 1, period) rows, bar t included (21 at the defaults).
    NaN: a NaN high[t], low[t] or a NaN close among the rows read gives NaN. A close not above 0 among the return
    bases or at bar t, or an H not above 0, gives NaN (never on real bars).
    Building the component raises for a vol_period below 2 or a period below 1.

    WHY THIS CANNOT LEAK: it reads high[t], low[t] and the closes of the last max(vol_period + 1, period) rows,
    all at or before bar t (the last row of data); no later row is read.
    """

    def __init__(self, name="RangeInUsualMovesNearHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"RangeInUsualMovesTimesHighProximityComponent: vol_period must be >= 2, got {self.vol_period}")
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(
                f"RangeInUsualMovesTimesHighProximityComponent: period must be >= 1, got {self.period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).to_numpy()
        hi = float(data['high'].astype(float).iloc[-1])
        lo = float(data['low'].astype(float).iloc[-1])
        n = self.get_required_periods()
        window = close[-n:]
        if np.isnan(window).any() or np.isnan(hi) or np.isnan(lo):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rc = close[-(self.vol_period + 1):]
        bases = rc[:-1]
        ct = float(close[-1])
        if (bases <= 0).any() or not ct > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = rc[1:] / rc[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        H = float(np.max(close[-self.period:]))
        if not H > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        D = (H - ct) / H * 100.0
        prox = 1.0 / (1.0 + D)
        if s == 0:
            value = 0.0
        else:
            value = (hi - lo) / ct / s * prox
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'range_in_usual_moves': ((hi - lo) / ct / s) if s != 0 else 0.0,
                           'std': s, 'closing_high': H, 'distance_pct': D, 'proximity': prox}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.vol_period + 1, self.period)
```

```python hand
def hand(df, params):
    import math
    vp = int(params.get("vol_period", 20))
    p = int(params.get("period", 20))
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(c) - 1
    need = max(vp + 1, p)
    for k in range(need):
        if c[t - k] != c[t - k]:
            return float("nan")
    if h[t] != h[t] or l[t] != l[t]:
        return float("nan")
    if not c[t] > 0:
        return float("nan")
    # one-bar returns j = t-vp+1 .. t
    rets = []
    for j in range(t - vp + 1, t + 1):
        if not c[j - 1] > 0:
            return float("nan")
        rets.append(c[j] / c[j - 1] - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var = var + (x - m) * (x - m)
    s = math.sqrt(var / (len(rets) - 1))
    # highest close of bars t-p+1 .. t
    H = c[t]
    for k in range(p):
        if c[t - k] > H:
            H = c[t - k]
    if not H > 0:
        return float("nan")
    D = (H - c[t]) / H * 100.0
    if s == 0:
        return 0.0
    return (h[t] - l[t]) / c[t] / s * (1.0 / (1.0 + D))
```

classing: {"information": "price", "reading": "agitation", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "several rules combined", "why": "the day's high-low range in usual 20-day one-bar moves, times 1 / (1 + percent distance below the 20-day closing high)"}

checks:
RangeInUsualMovesTimesHighProximityComponent: every check passed
the bot's suite: = 1723 passed, 16 skipped, 75 deselected, 95636 warnings in 177.01s (0:02:57) ==
