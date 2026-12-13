# FloorTouchCountComponent: night20261210_c3_run | 122-03_floor-break-after-many-tests_1d | FloorTouchCountComponent

## attempt 1

answer: built
class: FloorTouchCountComponent
settings: {"period": 20, "band": 1.0, "gate": "none"}
reason: No component counts the days whose low tested the prior window's lowest low and closed above it. `SwingHighClusterCountComponent` (`pivot` "low") and `TouchWeightedSupportBreakDepthComponent` count strict swing lows, not every bar near the floor. `StallUnderHighCountComponent` counts closes under a prior high, not lows on a prior low. The optional break gate is a `gate` setting whose default leaves the plain count.

table: Regime measures
row: | `FloorTouchCountComponent` | `period` (20), `band` (1.0), `gate` ("none") | L = min(low[t-`period`] .. low[t-1]), bar t excluded. N = the number of bars i in t-`period` .. t-1 with (low[i] − L) / L x 100 <= `band` and close[i] > L. `gate` "none": N. `gate` "break": N when close[t] < L, else 0 | 0 to `period` (0 to 20), integers, never negative; no direction. The bar that set L counts whenever it closed above its low, so N is usually 1 or more. N grows by one with each further bar of the window that tested the floor and held it. With "break" it is 0 unless bar t closes under L | regime measure | bars | `period` + 1 (21) | low and close (bars t-`period` .. t-1); close[t] with "break" only. A NaN low or close in the window, or with "break" a NaN close[t], gives NaN. An L not above 0 gives NaN (never on real bars). These settings raise when the component is built: `period` not an integer >= 1, `band` not a finite number >= 0, `gate` other than "none" or "break" | stateless. Bar t's own low cannot lower L or add a touch. The band is in percent of L, above it. A bar whose close equals L is not counted as held. The value steps by whole bars as touches enter or leave the window and as L changes. With "break" it jumps between 0 and N where close[t] crosses L. "break" is the product the wish names optionally; a regime rule on `DistanceFromHighComponent` (`extreme` "low", `source` "high", `exclude_current` 1, `period` 20) `lt` 0 gives the same gate. No `scaling_factor`: scale it with transforms |

```python class
class FloorTouchCountComponent(SubStrategyComponent):
    """
    How many days of the prior window tested the window's floor and held it:

        L = min(low[t-period] .. low[t-1])                       (bar t excluded)
        N = #{ i in t-period .. t-1 : (low[i] - L) / L x 100 <= band  and  close[i] > L }
        gate = "none" (default):  raw_value = N
        gate = "break":           raw_value = N if close[t] < L else 0

    Range: integers 0 to period, never negative, with no direction. The bar that set L counts when it closed
    above its own low. With "break" the value is 0 unless bar t closes under the floor.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN low or close in bars t-period .. t-1 gives NaN. With "break", a NaN close[t] also gives NaN.
    An L not above 0 gives NaN (never on real bars).
    Building raises for a period that is not an integer >= 1, a band that is not a finite number >= 0, or a
    gate other than "none" or "break".

    WHY THIS CANNOT LEAK: it reads the low and close of bars t-period .. t-1 and, with gate "break", close[t].
    All of these are rows up to and including the last row of data (bar t); no later row is read.
    """

    def __init__(self, name="FloorTouchCount", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 20)
        if isinstance(p, bool):
            raise ValueError(f"FloorTouchCountComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"FloorTouchCountComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"FloorTouchCountComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        b = self.parameters.get("band", 1.0)
        try:
            b_f = float(b)
        except (TypeError, ValueError):
            raise ValueError(f"FloorTouchCountComponent: band must be a finite number >= 0, got {b!r}")
        if isinstance(b, bool) or not np.isfinite(b_f) or b_f < 0:
            raise ValueError(f"FloorTouchCountComponent: band must be a finite number >= 0, got {b!r}")
        self.band = b_f
        g = self.parameters.get("gate", "none")
        if g not in ("none", "break"):
            raise ValueError(f"FloorTouchCountComponent: gate must be 'none' or 'break', got {g!r}")
        self.gate = g
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        low = data['low'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        n = len(low)
        w_low = low[n - 1 - self.period:n - 1]
        w_close = close[n - 1 - self.period:n - 1]
        if np.isnan(w_low).any() or np.isnan(w_close).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        floor = float(w_low.min())
        if not floor > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        near = (w_low - floor) / floor * 100.0 <= self.band
        held = w_close > floor
        count = float(np.sum(near & held))
        if self.gate == "break":
            c = float(close[-1])
            if np.isnan(c):
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            value = count if c < floor else 0.0
        else:
            value = count
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'floor': floor, 'touches': count, 'gate': self.gate}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1
```

```python hand
def hand(df, params):
    period = int(params.get("period", 20))
    band = float(params.get("band", 1.0))
    gate = params.get("gate", "none")
    lows = [float(x) for x in list(df["low"])]
    closes = [float(x) for x in list(df["close"])]
    t = len(lows) - 1
    idx = list(range(t - period, t))
    for i in idx:
        if lows[i] != lows[i] or closes[i] != closes[i]:
            return float("nan")
    floor = lows[idx[0]]
    for i in idx:
        if lows[i] < floor:
            floor = lows[i]
    if not floor > 0:
        return float("nan")
    count = 0
    for i in idx:
        if (lows[i] - floor) / floor * 100.0 <= band and closes[i] > floor:
            count = count + 1
    if gate == "break":
        c = closes[t]
        if c != c:
            return float("nan")
        return float(count) if c < floor else 0.0
    return float(count)
```

classing: {"information": "price", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "support and resistance", "method": "one rule", "why": "counts the prior-window days whose low came within band percent of the window's lowest low and closed above it (gate=break: reading break, direction -1, method several rules combined, only when close[t] is under that low)"}

checks:
FloorTouchCountComponent: every check passed
the bot's suite: = 1832 passed, 16 skipped, 75 deselected, 97237 warnings in 524.01s (0:08:44) ==
