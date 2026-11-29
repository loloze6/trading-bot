# UpBarShareOfRiseComponent: night11_riserun_run | 091-03_one-sided-rise-share-reverses_4h | UpBarShareOfRiseComponent

## attempt 1

answer: built
class: UpBarShareOfRiseComponent
settings: {"period": 6}
reason: No catalogue component counts the up closes of a window. `TopGainsShareOfRiseComponent` and `LossShareBeyondLargestComponent` weigh the sizes of the moves, and `UpCloseStreakLengthComponent` counts only the current consecutive run, so a new class is needed for this share of up bars gated on a net rise.

table: Regime measures
row: | `UpBarShareOfRiseComponent` | `period` (6) | (number of bars i in t-`period`+1 .. t with close[i] > close[i-1]) / `period` when close[t] > close[t-`period`], else 0 | 0, or 1/`period` to 1 (a net rise needs at least one up bar); never negative; no direction. It is 0 when the window did not rise, grows by 1/`period` with each further up bar of a rising window, and is 1 when every bar of the rise closed up | graded | dimensionless (share of the window's bars) | `period` + 1 (7) | closes only (last `period` + 1 rows). A NaN close among them gives NaN. These settings raise when the component is built: `period` < 2 | stateless. A flat bar (equal close) is not an up bar. The value steps by 1/`period` as bars enter or leave the window, and it jumps between 0 and at least 1/`period` where close[t] crosses close[t-`period`]. It counts bars, not the sizes of the moves, so it is not `TopGainsShareOfRiseComponent`. No `scaling_factor`: scale it with transforms |

```python class
class UpBarShareOfRiseComponent(SubStrategyComponent):
    """
    The share of up closes in a rising window, on every bar:

        U = number of bars i in t-period+1 .. t with close[i] > close[i-1]
        raw_value = U / period   when close[t] > close[t-period]
        raw_value = 0.0          otherwise (the window did not rise)

    Range: 0, or 1/period to 1 (a net rise needs at least one up bar). Never negative, no direction.
    It grows by 1/period with each further up bar of a rising window and is 1 when every bar closed up.
    A flat bar (equal close) is not an up bar.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN close among the last period + 1 rows gives NaN.
    Building the component raises for a period below 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bars
    t-period .. t, where bar t is the last row; a bar's close is known at that bar's close.
    """

    def __init__(self, name="UpBarShareOfRise", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 6))
        if self.period < 2:
            raise ValueError(f"UpBarShareOfRiseComponent: period must be >= 2, got {self.period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).iloc[-(self.period + 1):].to_numpy()
        if np.isnan(c).any():
            self._raw_value = float("nan")
        else:
            ups = int(np.sum(c[1:] > c[:-1]))
            if c[-1] > c[0]:
                self._raw_value = float(ups / self.period)
            else:
                self._raw_value = 0.0
            self.debug_info = {"up_bars": ups, "net_rise": bool(c[-1] > c[0])}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 6))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    window = c[t - n: t + 1]
    for x in window:
        if x != x:
            return float("nan")
    if not c[t] > c[t - n]:
        return 0.0
    count = 0
    for i in range(t - n + 1, t + 1):
        if c[i] > c[i - 1]:
            count = count + 1
    return count / n
```

checks:
UpBarShareOfRiseComponent: every check passed
the bot's suite: = 1693 passed, 16 skipped, 75 deselected, 95636 warnings in 159.44s (0:02:39) ==
