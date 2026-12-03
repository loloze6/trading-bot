# LowToAverageClosedShareComponent: night20261203_r04_run | 096-02_rally-share-of-gap-fades_1d | GapToAverageClosedShare

## attempt 1

answer: built
class: LowToAverageClosedShareComponent
settings: {"low_period": 10, "ma_period": 200}
reason: No component in the catalogue places the close between a recent low and a long simple moving average. The nearest ones each measure from one reference only: `DistanceFromHighComponent` "low" measures from the low, and `MovingAverageDistanceComponent` measures from the average. Neither gives the share of the low-to-average gap the close has recovered, so this one new class computes it.

table: Directional components
row: | `LowToAverageClosedShareComponent` | `low_period` (10), `ma_period` (200) | With L = min(low[t-`low_period`+1 .. t]) and M = mean(close[t-`ma_period`+1 .. t]), bar t included in both: min(1, max(0, (close[t] − L) / (M − L))) when M > L, else 0.0 | 0 to 1, never negative. It is 0 with the close at the `low_period`-bar low. It rises linearly to 1 as the close climbs to the `ma_period` SMA and stays at 1 at or above it. It is 0 when the SMA is at or below the low. It grows with a rise | graded | dimensionless (share of the low-to-average gap closed) | max(`low_period`, `ma_period`) (200) | low (last `low_period` rows) and close (last `ma_period` rows). A NaN among them gives NaN. These settings raise when the component is built: `low_period` < 1, `ma_period` < 2 | stateless. Continuous in the prices while M > L. It jumps from 1 to 0 where the SMA falls to the low, which needs the close above an SMA lying under the 10-bar low. It saturates at 1 above the SMA. Ignores the open and the volume. No `scaling_factor`: scale it with transforms |

```python class
class LowToAverageClosedShareComponent(SubStrategyComponent):
    """
    Share of the gap between the recent low and the long simple average that the close has closed:

        L = min(low[t - low_period + 1 .. t])      (bar t included)
        M = mean(close[t - ma_period + 1 .. t])    (bar t included)
        raw_value = min(1, max(0, (close[t] - L) / (M - L)))  when M > L
        raw_value = 0.0                                       when M <= L

    Range and sign: 0 to 1, never negative. It is 0 with the close at the low_period-bar low, rises linearly to 1 as
    the close reaches the ma_period SMA, and stays at 1 above it. It grows with a rise of the close.
    Warm-up: max(low_period, ma_period) rows, bar t included.
    NaN: a NaN low in the last low_period rows or a NaN close in the last ma_period rows gives NaN.
    Building the component raises for a low_period below 1 or an ma_period below 2.

    WHY THIS CANNOT LEAK: it reads only the `low` column of the last low_period rows and the `close` column of the
    last ma_period rows of data, all at or before bar t (the last row); each is known at its bar's close.
    """

    def __init__(self, name="LowToAverageClosedShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.low_period = int(self.parameters.get("low_period", 10))
        if self.low_period < 1:
            raise ValueError(f"LowToAverageClosedShareComponent: low_period must be >= 1, got {self.low_period}")
        self.ma_period = int(self.parameters.get("ma_period", 200))
        if self.ma_period < 2:
            raise ValueError(f"LowToAverageClosedShareComponent: ma_period must be >= 2, got {self.ma_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data["close"].astype(float).to_numpy()[-self.ma_period:]
        lows = data["low"].astype(float).to_numpy()[-self.low_period:]
        if np.isnan(closes).any() or np.isnan(lows).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        m = float(closes.mean())
        lo = float(lows.min())
        c = float(closes[-1])
        if m > lo:
            x = (c - lo) / (m - lo)
            x = min(1.0, max(0.0, x))
        else:
            x = 0.0
        self._raw_value = float(x)
        self.confidence = 1.0
        self.debug_info = {"low": lo, "sma": m, "close": c}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.low_period, self.ma_period)
```

```python hand
def hand(df, params):
    lp = int(params.get("low_period", 10))
    mp = int(params.get("ma_period", 200))
    closes = [float(x) for x in list(df["close"])]
    lows = [float(x) for x in list(df["low"])]
    t = len(closes) - 1
    window_c = [closes[t - k] for k in range(mp)]
    window_l = [lows[t - k] for k in range(lp)]
    for v in window_c + window_l:
        if v != v:
            return float("nan")
    total = 0.0
    for v in window_c:
        total += v
    sma = total / mp
    low = window_l[0]
    for v in window_l:
        if v < low:
            low = v
    if not sma > low:
        return 0.0
    share = (closes[t] - low) / (sma - low)
    if share < 0.0:
        share = 0.0
    if share > 1.0:
        share = 1.0
    return share
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "where the close sits between its 10-day low and its 200-day SMA, as the share of that gap closed, clipped to 0..1"}

checks:
LowToAverageClosedShareComponent: every check passed
the bot's suite: = 1695 passed, 16 skipped, 75 deselected, 95636 warnings in 138.75s (0:02:18) ==
