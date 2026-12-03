# LargestScaledRiseInWindowComponent: loop20261203b_r05_run | 063-01.d2.e1.e1.e1.e1.e1.e2.e1_recent-big-day-continues_1d | LargestScaledRiseInWindowComponent

## attempt 1

answer: built
class: LargestScaledRiseInWindowComponent
settings: {"period": 5, "vol_period": 20}
reason: No component of the catalogue measures the largest one-bar rise over a recent window in usual one-bar swings. `VolatilityScaledReturnComponent` (`period` 1) scales only bar t's own move, and `FallCloseLocationComponent` "up" and `ScaledFallRangeMultipleComponent` "up" also read a single stretch. A new class computes the measure, with the window and the swing window as settings.

table: Directional components
row: | `LargestScaledRiseInWindowComponent` | `period` (5), `vol_period` (20) | max over i = t-`period`+1 .. t of max(0, close[i] / close[i-1] − 1) / s, where s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t, bar t's included; 0.0 when s = 0 | 0 and up, unbounded above, never negative; grows with a rise. It is 0 when no bar of the window closed up, and grows linearly with the window's biggest up-bar in usual one-bar swings | graded | usual one-bar moves | max(`period`, `vol_period`) + 1 (21) | closes only (last max(`period`, `vol_period`) + 1 rows). A NaN close among them gives NaN. A close not above 0 among the return bases gives NaN (never on real bars). s = 0 (a flat return window, never on real bars) gives 0.0. These settings raise when the component is built: `period` < 1, `vol_period` < 2 | stateless. With `period` 1 it equals `VolatilityScaledReturnComponent` (`period` 1, `vol_period`) clipped at 0. It is continuous in the closes, and it steps down when the biggest up-bar leaves the window. A flat bar (equal close) adds 0. On 1d bars the defaults give the largest daily rise of the last 5 days in usual 20-day daily swings. No `scaling_factor`: scale it with transforms |

```python class
class LargestScaledRiseInWindowComponent(SubStrategyComponent):
    """
    The largest one-bar rise of a recent window, in usual one-bar swings:

        r[i] = close[i] / close[i-1] - 1
        s    = std (ddof 1) of r[j], j = t - vol_period + 1 .. t   (bar t's return included)
        raw_value = max over i = t - period + 1 .. t of max(0, r[i]) / s
        raw_value = 0.0 when s = 0 (a flat return window, never seen on real bars)

    Range: 0 and up, unbounded above, never negative. It is 0 when no bar of the window closed up, and it grows
    linearly with the size of the window's biggest up-bar counted in usual one-bar swings. It grows with a rise.
    Warm-up: max(period, vol_period) + 1 rows, bar t included.
    NaN: a NaN close among the last max(period, vol_period) + 1 rows gives NaN. A close not above 0 among the
    return bases gives NaN (never on real bars).
    Building the component raises for a period below 1 or a vol_period below 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, vol_period) + 1 rows of data,
    bar t (the last row) included and no later row; a bar's close is known at that bar's close.
    """

    def __init__(self, name="LargestScaledRise", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 5))
        if self.period < 1:
            raise ValueError(f"LargestScaledRiseInWindowComponent: period must be >= 1, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"LargestScaledRiseInWindowComponent: vol_period must be >= 2, got {self.vol_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).iloc[-n:].to_numpy()
        if np.isnan(c).any() or (c[:-1] <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[1:] / c[:-1] - 1.0
        s = float(np.std(r[-self.vol_period:], ddof=1))
        top = float(np.maximum(r[-self.period:], 0.0).max())
        if not s > 0:
            self._raw_value = 0.0
        else:
            self._raw_value = float(top / s)
        self.confidence = 1.0
        self.debug_info = {'largest_rise': top, 'swing': s}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period, self.vol_period) + 1
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 5))
    v = int(params.get("vol_period", 20))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(p, v) + 1
    rows = c[t - need + 1:]
    for x in rows:
        if x != x:
            return float("nan")
    for x in rows[:-1]:
        if not x > 0:
            return float("nan")
    # usual swing: std (ddof 1) of the v one-bar returns ending at bar t
    rets = []
    for j in range(t - v + 1, t + 1):
        rets.append(c[j] / c[j - 1] - 1.0)
    mean = 0.0
    for x in rets:
        mean = mean + x
    mean = mean / len(rets)
    ss = 0.0
    for x in rets:
        ss = ss + (x - mean) * (x - mean)
    s = math.sqrt(ss / (len(rets) - 1))
    # largest rise of the window t-p+1 .. t, clipped at 0
    best = 0.0
    for i in range(t - p + 1, t + 1):
        rise = c[i] / c[i - 1] - 1.0
        if rise > best:
            best = rise
    if not s > 0:
        return 0.0
    return best / s
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "the largest one-bar rise of the last period bars, divided by the std of the last vol_period one-bar returns"}

checks:
LargestScaledRiseInWindowComponent: every check passed
the bot's suite: = 1701 passed, 16 skipped, 75 deselected, 95636 warnings in 153.38s (0:02:33) ==
