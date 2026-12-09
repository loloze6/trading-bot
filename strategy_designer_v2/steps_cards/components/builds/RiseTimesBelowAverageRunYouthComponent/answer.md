# RiseTimesBelowAverageRunYouthComponent: night20261208_r01_run | 114-02_young-fall-bounce-given-back_1d | RiseTimesFallingStateYouth

## attempt 1

answer: built
class: RiseTimesBelowAverageRunYouthComponent
settings: {"rise_period": 5, "ma_period": 200, "min_run": 20, "max_bars": 365}
reason: No component multiplies a recent rise by a weight that decays with the age of a below-SMA run. `MovingAverageAgeComponent` and `BelowAverageAgitatedAgeComponent` count the run, but they are regime ages with no rise factor and no 1/(1 + a) decay, and no config step multiplies two components. This class computes the measure from the coin's closes.

table: Directional components
row: | `RiseTimesBelowAverageRunYouthComponent` | `rise_period` (5), `ma_period` (200), `min_run` (20), `max_bars` (365) | max(0, close[t] / close[t-`rise_period`] − 1) x 100 x 1 / (1 + a), with a = n − `min_run` when n >= `min_run`, else the output is 0. n = the number of consecutive bars i ending at t (bar t included) with close[i] < mean(close[i-`ma_period`+1 .. i]), capped at `max_bars`. With the defaults: the 5-bar rise in percent / (1 + bars since the close's run under its SMA200 reached 20 bars) | 0 and up, unbounded above, never negative. It is 0 when the `rise_period`-bar return is 0 or negative, and 0 when the close has not been under its SMA for `min_run` bars in a row. It grows with the rise. The weight is 1 on the bar the run reaches `min_run` and shrinks smoothly as the run ages (down to 1 / (1 + `max_bars` − `min_run`)) | graded | percent x weight (0 to 1) | max(`ma_period` + `max_bars` − 1, `rise_period` + 1) (564) | Closes only (the last (warmup) rows). A NaN close among them gives NaN, and so does a close not above 0 there (never on real bars). These settings raise when the component is built: `rise_period` < 1, `ma_period` < 2, `min_run` < 1, `max_bars` < `min_run` | Stateless. A tie close = SMA counts as not below and ends the run. The cap binds only on a run longer than `max_bars` bars. The weight is then 1 / (1 + `max_bars` − `min_run`) instead of a smaller value, which changes the output by less than 1/346 of the rise at the defaults. The value jumps from 0 to the full rise on the bar the run reaches `min_run`, and to 0 when the run ends. It is continuous in the closes otherwise. One-sided, a bounce-in-a-young-falling-state reading. No `scaling_factor`: scale it with transforms |

```python class
class RiseTimesBelowAverageRunYouthComponent(SubStrategyComponent):
    """
    A recent rise, weighted by how young the close's run under its simple moving average is:

        R = max(0, close[t] / close[t - rise_period] - 1) x 100
        below(i) = close[i] < mean(close[i - ma_period + 1 .. i])      (a tie is not below)
        n = number of consecutive bars i ending at t (bar t included) with below(i), capped at max_bars
        n < min_run:  raw_value = 0
        n >= min_run: a = n - min_run, raw_value = R x 1 / (1 + a)

    Defaults: rise_period 5, ma_period 200, min_run 20, max_bars 365. On 1d bars this is the 5-day rise in percent,
    divided by 1 + the number of days since the close's run under its 200-day SMA reached 20 days in a row.

    Range: 0 and up, unbounded above, never negative. The value is 0 when the rise_period-bar return is not
    positive or when no run of min_run bars is under way. The weight is 1 on the bar the run reaches min_run and
    shrinks smoothly as the run ages. The cap binds only on a run longer than max_bars bars.
    Warm-up: max(ma_period + max_bars - 1, rise_period + 1) rows, bar t included (564 at the defaults).

    NaN: a NaN close among the warm-up rows gives NaN, and so does a close not above 0 there (never on real bars).
    Building the component raises for rise_period < 1, ma_period < 2, min_run < 1 or max_bars < min_run.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(ma_period + max_bars - 1,
    rise_period + 1) rows of data, the last being bar t. Each SMA uses closes up to its own bar i <= t.
    """

    def __init__(self, name="RiseBelowAvgYouth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.rise_period = int(self.parameters.get("rise_period", 5))
        self.ma_period = int(self.parameters.get("ma_period", 200))
        self.min_run = int(self.parameters.get("min_run", 20))
        self.max_bars = int(self.parameters.get("max_bars", 365))
        if self.rise_period < 1:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: rise_period must be >= 1, got {self.rise_period}")
        if self.ma_period < 2:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: ma_period must be >= 2, got {self.ma_period}")
        if self.min_run < 1:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: min_run must be >= 1, got {self.min_run}")
        if self.max_bars < self.min_run:
            raise ValueError(
                f"RiseTimesBelowAverageRunYouthComponent: max_bars must be >= min_run, got {self.max_bars}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        last = len(c) - 1
        n = 0
        for k in range(self.max_bars):
            i = last - k
            sma = float(np.mean(c[i - self.ma_period + 1:i + 1]))
            if c[i] < sma:
                n += 1
            else:
                break
        rise = max(0.0, c[last] / c[last - self.rise_period] - 1.0) * 100.0
        if n < self.min_run:
            value = 0.0
            a = None
        else:
            a = n - self.min_run
            value = rise / (1.0 + a)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"run_bars": n, "age_since_min_run": a, "rise_percent": rise}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.ma_period + self.max_bars - 1, self.rise_period + 1)
```

```python hand
def hand(df, params):
    rp = int(params.get("rise_period", 5))
    ma = int(params.get("ma_period", 200))
    mr = int(params.get("min_run", 20))
    mb = int(params.get("max_bars", 365))
    closes = [float(x) for x in list(df["close"])]
    need = max(ma + mb - 1, rp + 1)
    rows = closes[len(closes) - need:]
    for x in rows:
        if x != x or not x > 0:
            return float("nan")
    t = len(closes) - 1
    # length of the current run of closes strictly under their own SMA, capped at mb
    n = 0
    i = t
    while n < mb:
        total = 0.0
        for j in range(i - ma + 1, i + 1):
            total += closes[j]
        avg = total / ma
        if closes[i] < avg:
            n += 1
            i -= 1
        else:
            break
    if n < mr:
        return 0.0
    r = closes[t] / closes[t - rp] - 1.0
    if r < 0:
        r = 0.0
    a = n - mr
    return r * 100.0 / (1.0 + a)
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the rise_period-bar rise in percent, divided by 1 + the bars since the close's run under its SMA reached min_run bars, 0 outside such a run"}

checks:
RiseTimesBelowAverageRunYouthComponent: every check passed
the bot's suite: = 1826 passed, 16 skipped, 75 deselected, 97237 warnings in 556.80s (0:09:16) ==
