# BarFallInWindowRangeComponent: loop20261203b_r01_run | 106-02_down-day-range-push-rebound_1d | DownDayFallInRangeComponent

## attempt 1

answer: built
class: BarFallInWindowRangeComponent
settings: {"period": 20}
reason: No catalogue component divides the one-bar closing fall by the high-low range of the window around it. `FallCloseLocationComponent` "mean_bar_range" divides by the mean bar range and weights by the close location. `RiseTimesRangeMultipleComponent` multiplies a percent move by a range multiple. `NetMoveToRangeRatioComponent` measures the `period`-bar net move, not bar t's. So one new class computes this measure.

table: Directional components
row: | `BarFallInWindowRangeComponent` | `period` (20) | max(0, close[t-1] − close[t]) / (H − L), H = max(high[t-`period`+1 .. t]), L = min(low[t-`period`+1 .. t]), bar t included; 0.0 when H − L is 0 | 0 to 1 on real bars, never negative; no direction. It is 0 on up and flat bars and grows linearly as bar t's fall covers more of the window's range. It is bounded because close[t-1] <= high[t-1] <= H and close[t] >= low[t] >= L, both bars lying inside the window | graded | dimensionless (share of the window's high-low range) | `period` (20) | close (bars t-1 and t), high and low (last `period` rows). A NaN in any value read gives NaN, whatever the sign of the move. A zero range reads 0.0 (`period` identical flat bars; the fall is then 0 too). These settings raise when the component is built: `period` not an integer >= 2 | stateless. It is continuous in the prices and exactly 0 on every bar that did not close down. The range includes bar t, so bar t's own fall widens its base. `period` >= 2 keeps bar t-1 inside the window, which bounds the value at 1. It ignores the open and the volume. One-sided, a fall reading; the config's sign makes it trend or rebound. Not `NetMoveToRangeRatioComponent`, which is the `period`-bar net move. No `scaling_factor`: scale it with transforms |

```python class
class BarFallInWindowRangeComponent(SubStrategyComponent):
    """
    The current bar's closing fall as a share of the window's high-low range, on every bar:

        H = max(high[t - period + 1 .. t]),  L = min(low[t - period + 1 .. t])   (bar t included)
        raw_value = max(0, close[t-1] - close[t]) / (H - L),   0.0 when H - L == 0

    Range and sign: 0 to 1 on real bars, never negative, no direction. It is 0 on up and flat bars and grows
    linearly as the fall covers more of the range. It is bounded because bars t-1 and t both lie in the window
    (period >= 2), so close[t-1] <= H and close[t] >= L.
    Warm-up: period rows, bar t included (bar t-1 lies inside them).
    NaN: a NaN close[t] or close[t-1], or a NaN high or low among the last period rows, gives NaN.
    Building the component raises for a period that is not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the last period rows of data (high, low, and the closes of bars t-1 and t),
    the last row being bar t; every value is known at bar t's close.
    """

    def __init__(self, name="BarFallInWindowRange", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 20)
        if isinstance(p, bool):
            raise ValueError(f"BarFallInWindowRangeComponent: period must be an integer >= 2, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"BarFallInWindowRangeComponent: period must be an integer >= 2, got {p!r}")
        if p_int != p or p_int < 2:
            raise ValueError(f"BarFallInWindowRangeComponent: period must be an integer >= 2, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.period
        high = data['high'].astype(float).iloc[-n:].to_numpy()
        low = data['low'].astype(float).iloc[-n:].to_numpy()
        c_now = float(data['close'].iloc[-1])
        c_prev = float(data['close'].iloc[-2])
        if np.isnan(high).any() or np.isnan(low).any() or np.isnan(c_now) or np.isnan(c_prev):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        H = float(high.max())
        L = float(low.min())
        rng = H - L
        fall = max(0.0, c_prev - c_now)
        if rng == 0:
            self._raw_value = 0.0
        else:
            self._raw_value = float(fall / rng)
        self.confidence = 1.0
        self.debug_info = {'fall': fall, 'range_high': H, 'range_low': L}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period
```

```python hand
def hand(df, params):
    p = int(params.get("period", 20))
    highs = [float(x) for x in list(df["high"])]
    lows = [float(x) for x in list(df["low"])]
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    window_h = []
    window_l = []
    for i in range(t - p + 1, t + 1):
        window_h.append(highs[i])
        window_l.append(lows[i])
    values = window_h + window_l + [closes[t], closes[t - 1]]
    for x in values:
        if x != x:
            return float("nan")
    top = window_h[0]
    for x in window_h:
        if x > top:
            top = x
    bottom = window_l[0]
    for x in window_l:
        if x < bottom:
            bottom = x
    width = top - bottom
    drop = closes[t - 1] - closes[t]
    if drop < 0:
        drop = 0.0
    if width == 0:
        return 0.0
    return drop / width
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "bar t's closing fall divided by the high-low range of the last period bars, bar t included"}

checks:
BarFallInWindowRangeComponent: every check passed
the bot's suite: = 1701 passed, 16 skipped, 75 deselected, 95636 warnings in 137.37s (0:02:17) ==
