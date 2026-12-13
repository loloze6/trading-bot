# LegRecentFallShareComponent: night20261210_c2b_run | 122-02_concentrated-fall-share-rebound_1d | LegRecentFallShareComponent

## attempt 1

answer: built
class: LegRecentFallShareComponent
settings: {"period": 60, "recent": 3}
reason: No component measures the share of the current fall from the window's highest close that came in the last `recent` bars. `TopLossesShareOfFallComponent` measures the largest one-bar losses against a fixed-window net fall, and `DistanceFromHighComponent` gives the depth only. One new class computes this measure.

table: Directional components
row: | `LegRecentFallShareComponent` | `period` (60), `recent` (3) | j = the most recent bar of the highest close among close[t-`period`+1 .. t], bar t included. When close[t] < close[j]: min(1, max(0, close[t-`recent`] − close[t]) / (close[j] − close[t])). Otherwise 0 | 0 to 1, never negative; grows with a fall. It is 0 at the window's closing high and 0 when the last `recent` bars did not fall. It nears 1 as more of the leg down from the high came in the last `recent` bars. With `recent` < `period` the clip never binds, because close[t-`recent`] <= close[j] | graded | dimensionless (share of the leg's fall) | max(`period`, `recent` + 1) (60) | closes only (the last max(`period`, `recent` + 1) rows). A NaN close among them gives NaN. These settings raise when the component is built: `period` < 2, `recent` < 1 | stateless. Continuous in the closes while the same high stays j and the close is below it. It jumps when the high leaves the window or a new high is made. With `recent` >= `period`, close[t-`recent`] lies outside the window and the clip at 1 can bind. On 1d bars the defaults give the share of the fall from the 60-day closing high that came in the last 3 days. One-sided. No `scaling_factor`: scale it with transforms |

```python class
class LegRecentFallShareComponent(SubStrategyComponent):
    """
    Share of the current leg down from the window's closing high that came in the last `recent` bars:

        j     = the most recent bar of the highest close among close[t-period+1 .. t] (bar t included)
        leg   = close[j] - close[t]
        fall  = max(0, close[t-recent] - close[t])
        raw_value = min(1, fall / leg)  when close[t] < close[j]
        raw_value = 0                   otherwise (the close is at the window's high)

    Range: 0 to 1, never negative; grows with a fall (direction -1). It is 0 when the last `recent` bars did not
    fall, and nears 1 as more of the leg came in them. With recent < period, close[t-recent] <= close[j], so the
    clip at 1 never binds.
    Warm-up: max(period, recent + 1) rows, bar t included.
    NaN: a NaN close among the last max(period, recent + 1) rows gives NaN.
    Building the component raises for period < 2 or recent < 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, recent + 1) rows of data, the
    last row being bar t; no later row exists in data.
    """

    def __init__(self, name="LegRecentFallShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 60))
        if self.period < 2:
            raise ValueError(f"LegRecentFallShareComponent: period must be >= 2, got {self.period}")
        self.recent = int(self.parameters.get("recent", 3))
        if self.recent < 1:
            raise ValueError(f"LegRecentFallShareComponent: recent must be >= 1, got {self.recent}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = c[-self.period:]
        hi = float(w.max())
        j_back = len(w) - 1 - int(np.flatnonzero(w == hi)[-1])
        ct = float(c[-1])
        if ct < hi:
            fall = max(0.0, float(c[-1 - self.recent]) - ct)
            val = min(1.0, fall / (hi - ct))
        else:
            val = 0.0
        self._raw_value = float(val)
        self.confidence = 1.0
        self.debug_info = {"high": hi, "bars_since_high": j_back}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.recent + 1)
```

```python hand
def hand(df, params):
    period = int(params.get("period", 60))
    recent = int(params.get("recent", 3))
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    need = max(period, recent + 1)
    for k in range(need):
        x = closes[t - k]
        if x != x:
            return float("nan")
    # highest close of bars t-period+1 .. t, most recent on a tie
    j = t
    best = closes[t]
    for i in range(t, t - period, -1):
        if closes[i] > best:
            best = closes[i]
            j = i
    high = closes[j]
    if not closes[t] < high:
        return 0.0
    fall = closes[t - recent] - closes[t]
    if fall < 0:
        fall = 0.0
    share = fall / (high - closes[t])
    if share > 1.0:
        share = 1.0
    return share
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "share of the fall from the window's highest close that came in the last `recent` bars"}

checks:
LegRecentFallShareComponent: every check passed
the bot's suite: = 1832 passed, 16 skipped, 75 deselected, 97237 warnings in 439.25s (0:07:19) ==
