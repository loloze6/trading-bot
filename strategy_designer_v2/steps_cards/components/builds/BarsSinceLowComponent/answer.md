# BarsSinceLowComponent: loop20261203b_r09_run | 105-01_fresh-low-agitated-rebound_1d | BarsSinceLowComponent

## attempt 1

answer: built
class: BarsSinceLowComponent
settings: {"period": 30, "max_bars": 30}
reason: No component measures the age of the lowest low in a window. `BarsSinceHighComponent` counts the bars since the last close that topped every one of its own prior closes. That is a record event on closes, high side, which can lie outside the window. The wished measure is the position of the window's lowest `low`, so it is a different measure and gets a new class.

table: Regime measures
row: | `BarsSinceLowComponent` | `period` (30), `max_bars` (30) | max(0, `max_bars` − k). k = t − j, where j is the bar of the lowest low among low[t-`period`+1 .. t], bar t included. On a tie, j is the most recent such bar. k = 0 when bar t holds the low | min(`max_bars`, max(0, `max_bars` − `period` + 1)) to `max_bars`, integers, never negative, no direction. At the defaults it runs 1 to 30, because a low inside a 30-bar window is at most 29 bars old. It is `max_bars` on the bar of a fresh `period`-bar low and falls by one each bar after it. It reaches 0 only when `max_bars` < `period` | regime measure | bars | `period` (30) | low only (last `period` rows). A NaN low among them gives NaN. These settings raise when the component is built: `period` not an integer >= 1, `max_bars` not an integer >= 1 | Stateless. It is how recent the window's lowest low is, and the low-side counterpart in spirit of `BarsSinceHighComponent`. It is not that component: it does not read closes and does not need the low to beat bars before the window. It jumps up to `max_bars` when a new low is set, and it jumps down when the old low leaves the window and an older-in-window low takes over. It is for regime rules. No `scaling_factor` |

```python class
class BarsSinceLowComponent(SubStrategyComponent):
    """
    How recent the lowest low of the last `period` bars is, on every bar:

        W = low[t - period + 1 .. t]                   (bar t included)
        j = the bar of min(W), the most recent one on a tie
        k = t - j                                      (0 when bar t holds the low)
        raw_value = max(0, max_bars - k)

    Range: integers from min(max_bars, max(0, max_bars - period + 1)) to max_bars. The value is never negative and
    has no direction. At the defaults (period 30, max_bars 30) it runs 1 to 30. It is max_bars on the bar of a fresh
    period-bar low and one less for each bar after it.
    Warm-up: period rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `low` column of the last `period` rows of data, up to and including bar
    t (the last row). A bar's low is known at that bar's close.

    NaN: a NaN low among the last `period` rows gives NaN. A missing `low` column raises.
    Building the component raises for a period or a max_bars that is not an integer >= 1.
    """

    def __init__(self, name="BarsSinceLow", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        mb = self.parameters.get("max_bars", 30)
        for label, v in (("period", p), ("max_bars", mb)):
            if isinstance(v, bool):
                raise ValueError(f"BarsSinceLowComponent: {label} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"BarsSinceLowComponent: {label} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"BarsSinceLowComponent: {label} must be an integer >= 1, got {v!r}")
        self.period = int(p)
        self.max_bars = int(mb)
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        lows = data['low'].astype(float).iloc[-self.period:].to_numpy()
        if np.isnan(lows).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'bars_since_low': float("nan")}
            return
        m = lows.min()
        j = int(np.flatnonzero(lows == m)[-1])
        k = (self.period - 1) - j
        self._raw_value = float(max(0, self.max_bars - k))
        self.confidence = 1.0
        self.debug_info = {'bars_since_low': k, 'window_low': float(m)}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period
```

```python hand
def hand(df, params):
    period = int(params.get("period", 30))
    max_bars = int(params.get("max_bars", 30))
    lows = [float(x) for x in list(df["low"])]
    t = len(lows) - 1
    # walk back from bar t; keep the first bar met with the lowest low (most recent on a tie)
    best = None
    best_k = None
    for k in range(period):
        x = lows[t - k]
        if x != x:
            return float("nan")
        if best is None or x < best:
            best = x
            best_k = k
    v = max_bars - best_k
    if v < 0:
        v = 0
    return float(v)
```

classing: {"information": "price", "reading": "break", "source_of_return": "by sign", "direction": -1, "signal_form": "breakout", "method": "one rule", "why": "bars since the lowest low of the last period bars, counted down from max_bars: largest on a fresh period-bar low"}

checks:
BarsSinceLowComponent: every check passed
the bot's suite: = 1709 passed, 16 skipped, 75 deselected, 95636 warnings in 192.83s (0:03:12) ==
