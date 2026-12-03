# RangeInReturnStdComponent: loop20261203b_r03_run | 104-02_three-day-range-over-swing-rise_1d | MultiDayRangeInReturnStd

## attempt 1

answer: built
class: RangeInReturnStdComponent
settings: {"period": 3, "vol_period": 20}
reason: `RangeInReturnStdComponent` already measures a high-low range in percent of the close over the usual one-bar return swing, but only over bar t. A 3-bar stretch is the same measure over another window, so it becomes a new `period` setting. At its default of 1 the output is exactly today's.

table: Hedges and filters
row: | `RangeInReturnStdComponent` | `vol_period` (30), `period` (1) | (max(high[t-`period`+1 .. t]) − min(low[t-`period`+1 .. t])) / close[t] / s, s being the standard deviation (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t, bar t's included; 0.0 when s = 0. With `period` 1 (default) it is (high[t] − low[t]) / close[t] / s. With `period` 3, `vol_period` 20: (max(high[t-2..t]) − min(low[t-2..t])) / close[t] / s20 | 0 and up, unbounded above, never negative on real bars; no direction. It is 0 for a zero-range stretch and grows as the `period`-bar high-low stretch widens against the usual one-bar return swing | graded | usual one-bar moves (stretch range as a fraction of the close, over the std of simple returns) | max(`period`, `vol_period` + 1) (31; 21 at the wished settings) | high, low (last `period` rows); closes (last `vol_period` + 1 rows). A NaN in any value read gives NaN. A close not above 0 among those read gives NaN (never on real bars). s = 0 (a flat return window, never on real bars) gives 0.0. These settings raise when the component is built: `vol_period` < 2, `period` < 1 | stateless. `period` 1 (default) is the original output, unchanged. A `period` above 1 measures the high-low stretch of the last `period` bars, bar t included, against the current close. Continuous in the highs, lows and closes. Ignores the open and the volume. Not `RiseTimesRangeMultipleComponent`, whose base is the mean bar range. Not `RangeCompressionRatioComponent`, which sets one range against another. On 1d bars the wished settings give the 3-day high-low stretch in usual 20-day daily moves. No `scaling_factor`: scale it with transforms |

```python class
class RangeInReturnStdComponent(SubStrategyComponent):
    """
    The high-low stretch of the last `period` bars, in usual one-bar return swings, on every bar:

        H = max(high[t - period + 1 .. t]),  L = min(low[t - period + 1 .. t])   (bar t included)
        s = std (ddof 1) of r[j] = close[j] / close[j-1] - 1, j = t - vol_period + 1 .. t  (bar t's return included)
        raw_value = (H - L) / close[t] / s,  0.0 when s = 0

    period = 1 (default): (high[t] - low[t]) / close[t] / s, the original output, unchanged.
    period = 3, vol_period = 20: (max(high[t-2..t]) - min(low[t-2..t])) / close[t] / s20.
    Range: 0 and up, unbounded above, never negative on real bars (high >= low); no direction. It is 0 for a
    zero-range stretch and grows as the stretch widens against the usual one-bar swing. Graded.
    Warm-up: max(period, vol_period + 1) rows, bar t included (31 at the defaults).

    NaN: a NaN high or low in the last `period` rows, or a NaN close in the last vol_period + 1 rows, gives NaN.
    A close not above 0 among those closes gives NaN (never on real bars). s = 0 (a flat return window, never on
    real bars) gives 0.0. A missing column raises.
    Building the component raises for a vol_period below 2 or a period below 1.

    WHY THIS CANNOT LEAK: it reads only the high and low of the last `period` rows and the closes of the last
    vol_period + 1 rows of `data`, all ending at bar t (the last row); every value is known at bar t's close.
    """

    def __init__(self, name="RangeInReturnStd", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        vp = self.parameters.get("vol_period", 30)
        if isinstance(vp, bool) or int(vp) != vp:
            raise ValueError(f"RangeInReturnStdComponent: vol_period must be an integer >= 2, got {vp!r}")
        self.vol_period = int(vp)
        if self.vol_period < 2:
            raise ValueError(f"RangeInReturnStdComponent: vol_period must be >= 2, got {self.vol_period}")
        p = self.parameters.get("period", 1)
        if isinstance(p, bool) or int(p) != p:
            raise ValueError(f"RangeInReturnStdComponent: period must be an integer >= 1, got {p!r}")
        self.period = int(p)
        if self.period < 1:
            raise ValueError(f"RangeInReturnStdComponent: period must be >= 1, got {self.period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.vol_period
        closes = data["close"].astype(float).iloc[-(n + 1):].to_numpy()
        highs = data["high"].astype(float).iloc[-self.period:].to_numpy()
        lows = data["low"].astype(float).iloc[-self.period:].to_numpy()
        if np.isnan(closes).any() or np.isnan(highs).any() or np.isnan(lows).any():
            self._raw_value = float("nan")
        elif not (closes > 0).all():
            self._raw_value = float("nan")
        else:
            rets = closes[1:] / closes[:-1] - 1.0
            s = float(np.std(rets, ddof=1))
            stretch = float(highs.max() - lows.min())
            if not s > 0:
                self._raw_value = 0.0
            else:
                self._raw_value = float(stretch / closes[-1] / s)
            self.debug_info = {"stretch": stretch, "return_std": s, "period": self.period}
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period, self.vol_period + 1)
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 1))
    n = int(params.get("vol_period", 30))
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(c) - 1
    # stretch over bars t-p+1 .. t
    hs = [h[t - k] for k in range(p)]
    ls = [l[t - k] for k in range(p)]
    # closes t-n .. t give the n returns ending at t
    cs = [c[t - n + k] for k in range(n + 1)]
    for x in hs + ls + cs:
        if x != x:
            return float("nan")
    for x in cs:
        if not x > 0:
            return float("nan")
    top = hs[0]
    for x in hs:
        if x > top:
            top = x
    bottom = ls[0]
    for x in ls:
        if x < bottom:
            bottom = x
    rets = []
    for k in range(1, n + 1):
        rets.append(cs[k] / cs[k - 1] - 1.0)
    total = 0.0
    for r in rets:
        total = total + r
    mean = total / len(rets)
    ss = 0.0
    for r in rets:
        ss = ss + (r - mean) * (r - mean)
    s = math.sqrt(ss / (len(rets) - 1))
    if not s > 0:
        return 0.0
    return (top - bottom) / c[t] / s
```

classing: {"information": "price", "reading": "agitation", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the high-low stretch of the last `period` bars as a fraction of the close, in usual one-bar return swings (std of the last `vol_period` returns)"}

checks:
RangeInReturnStdComponent: every check passed
the bot's suite: = 1699 passed, 16 skipped, 75 deselected, 95636 warnings in 191.42s (0:03:11) ==
