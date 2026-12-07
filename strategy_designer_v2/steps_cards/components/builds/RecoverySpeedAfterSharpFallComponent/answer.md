# RecoverySpeedAfterSharpFallComponent: loop20261206_r03_run | 110-01_fast-recovery-speed-rise_1d | RecoverySpeedAfterSharpFall

## attempt 1

answer: built
class: RecoverySpeedAfterSharpFallComponent
settings: {"period": 10, "vol_period": 20, "k": 2.0}
reason: No catalogue component dates a sharp one-bar fall, measured against the prior swing, and then measures how fast the close regained the level before that fall. One new class computes this from closes only: the fall's depth in usual moves divided by the bars it took to regain that level.

table: Directional components
row: | `RecoverySpeedAfterSharpFallComponent` | `period` (10), `vol_period` (20), `k` (2.0) | (−r[i] / s(i)) / (t − i) when close[t] >= close[i-1] and i < t, else 0. r[j] = close[j] / close[j-1] − 1. s(i) = std (ddof 1) of the `vol_period` returns r[i-`vol_period`] .. r[i-1], so bar i's own return is not in it. i = the most recent bar in t-`period`+1 .. t with s(i) > 0 and r[i] <= −`k` x s(i). The output is 0 when no such bar exists, when i = t, or when close[t] < close[i-1] | 0 and up, unbounded above, never negative; no direction. It is 0 while no sharp fall lies in the window or the close is still under the pre-fall close. Once the close has regained that level it is at least `k` / (`period` − 1). It grows with the fall's depth in usual moves and as the recovery takes fewer bars | graded | usual one-bar moves per bar | `period` + `vol_period` + 1 (31) | Closes only (last `period` + `vol_period` + 1 rows). A NaN close among them gives NaN. A close not above 0 there gives NaN (never on real bars). A candidate bar with s(i) = 0 is not a fall. These settings raise when the component is built: `period` < 2, `vol_period` < 2, `k` not a finite number above 0 | stateless. Only the most recent sharp fall counts: a newer fall that has not been regained gives 0 even if an older one was regained. The value jumps from 0 to its reading where close[t] crosses close[i-1]. After that it shrinks as 1/d on later bars while the close holds the level, and it drops to 0 when the fall leaves the window. On 1d bars the defaults give a 2-sigma daily fall within the last 10 days, against the prior 20 days' swing, and how fast it was regained. No `scaling_factor`: scale it with transforms |

```python class
class RecoverySpeedAfterSharpFallComponent(SubStrategyComponent):
    """
    Speed of the recovery after the most recent sharp one-bar fall, on every bar:

        r[j] = close[j] / close[j-1] - 1
        s(i) = std (ddof 1) of r[i-vol_period] .. r[i-1]   (the prior returns, bar i's own excluded)
        i    = the most recent bar in t-period+1 .. t with s(i) > 0 and r[i] <= -k x s(i)
        d    = t - i
        raw_value = (-r[i] / s(i)) / d   when such an i exists, d >= 1 and close[t] >= close[i-1]
        raw_value = 0.0                  otherwise (no sharp fall, i = t, or the close still under close[i-1])

    Range: 0 and up, unbounded above, never negative; no direction. When non-zero it is at least k / (period - 1).
    It grows with the fall's depth in usual moves and as the bars taken to regain close[i-1] get fewer.
    Warm-up: period + vol_period + 1 rows, bar t included.
    NaN: a NaN close in the last period + vol_period + 1 rows gives NaN; a close not above 0 there gives NaN
    (never on real bars).
    Building the component raises for period < 2, vol_period < 2, or k not a finite number above 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + vol_period + 1 rows of data, the
    last of which is bar t; no later row exists in data.
    """

    def __init__(self, name="RecoverySpeedAfterSharpFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 10))
        if self.period < 2:
            raise ValueError(f"RecoverySpeedAfterSharpFallComponent: period must be >= 2, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"RecoverySpeedAfterSharpFallComponent: vol_period must be >= 2, got {self.vol_period}")
        try:
            self.k = float(self.parameters.get("k", 2.0))
        except (TypeError, ValueError):
            raise ValueError("RecoverySpeedAfterSharpFallComponent: k must be a finite number above 0")
        if not np.isfinite(self.k) or not self.k > 0:
            raise ValueError(f"RecoverySpeedAfterSharpFallComponent: k must be a finite number above 0, got {self.k}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        w = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-w:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[1:] / c[:-1] - 1.0
        n = len(r)
        value = 0.0
        found = None
        for m in range(n - 1, n - 1 - self.period, -1):
            prior = r[m - self.vol_period:m]
            s = float(np.std(prior, ddof=1))
            if s > 0 and r[m] <= -self.k * s:
                found = m
                d = n - 1 - m
                if d >= 1 and c[-1] >= c[m]:
                    value = float((-r[m] / s) / d)
                self.debug_info = {'bars_since_fall': d, 'fall_depth_usual_moves': float(-r[m] / s),
                                   'pre_fall_close': float(c[m])}
                break
        if found is None:
            self.debug_info = {'bars_since_fall': None}
        self._raw_value = value
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.vol_period + 1
```

```python hand
def hand(df, params):
    import math
    period = int(params.get("period", 10))
    vp = int(params.get("vol_period", 20))
    k = float(params.get("k", 2.0))
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    first = t - (period + vp)
    for idx in range(first, t + 1):
        x = closes[idx]
        if x != x or not x > 0:
            return float("nan")

    def ret(j):
        return closes[j] / closes[j - 1] - 1.0

    def std1(xs):
        mu = sum(xs) / len(xs)
        acc = 0.0
        for x in xs:
            acc += (x - mu) ** 2
        return math.sqrt(acc / (len(xs) - 1))

    i = t
    while i >= t - period + 1:
        prior = [ret(j) for j in range(i - vp, i)]
        s = std1(prior)
        ri = ret(i)
        if s > 0 and ri <= -k * s:
            d = t - i
            if d >= 1 and closes[t] >= closes[i - 1]:
                return (-ri / s) / d
            return 0.0
        i -= 1
    return 0.0
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "depth of the most recent sharp one-bar fall in prior-swing units, divided by the bars taken for the close to regain the pre-fall close; 0 until regained"}

checks:
RecoverySpeedAfterSharpFallComponent: every check passed
the bot's suite: = 1722 passed, 16 skipped, 75 deselected, 95636 warnings in 192.17s (0:03:12) ==
