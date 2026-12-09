# RiseTimesBelowAverageRunYouthComponent: night20261208_r01_run | 114-03.g2.b2_young-decline-bounce-five-days_1d | YoungFallWeightedReturn

## attempt 1

answer: built
class: RiseTimesBelowAverageRunYouthComponent
settings: {"rise_period": 10, "ma_period": 200, "min_run": 20, "form": "signed"}
reason: `RiseTimesBelowAverageRunYouthComponent` already computes the rise weighted by the youth of the run under the SMA. However, it clips the return at 0 and outputs 0 until the run reaches `min_run` bars. The wish keeps the signed return and the weight 1 / (1 + max(0, n − 20)) on every bar, which no config step gives. So the class is written again with a `form` setting, "signed", whose default "rise" keeps today's output. The default `max_bars` of 365 caps n only on a run longer than 365 bars, and the weight is then 1/346 instead of smaller.

table: Directional components
row: | `RiseTimesBelowAverageRunYouthComponent` | `rise_period` (5), `ma_period` (200), `min_run` (20), `max_bars` (365), `form` ("rise") | R = close[t] / close[t-`rise_period`] − 1. n = the number of consecutive bars i ending at t (bar t included) with close[i] < mean(close[i-`ma_period`+1 .. i]), capped at `max_bars`. `form` "rise": max(0, R) x 100 x 1 / (1 + n − `min_run`) when n >= `min_run`, else 0. `form` "signed": R x 100 x 1 / (1 + max(0, n − `min_run`)). With `rise_period` 10, `ma_period` 200, `min_run` 20, "signed": (close[t] / close[t-10] − 1) x 100 / (1 + max(0, n − 20)) | "rise": 0 and up, unbounded above, never negative. It is 0 when the return is 0 or negative, or when the run under the SMA is shorter than `min_run`. "signed": −100 and up, unbounded above, signed like the `rise_period`-bar return, 0 for a flat move. Its weight is 1 while n <= `min_run` (above the SMA included) and shrinks smoothly as the run ages past `min_run`, down to 1 / (1 + `max_bars` − `min_run`). Both grow with a rise | graded | percent x weight (0 to 1) | max(`ma_period` + `max_bars` − 1, `rise_period` + 1) (564) | Closes only (the last (warmup) rows). A NaN close among them gives NaN, and so does a close not above 0 there (never on real bars). These settings raise when the component is built: `rise_period` < 1, `ma_period` < 2, `min_run` < 1, `max_bars` < `min_run`, `form` other than "rise" or "signed" | Stateless. `form` "rise" (default) is the original output, unchanged. "signed" keeps the sign of the return and drops the `min_run` gate: weight 1 / (1 + max(0, n − `min_run`)). No config step undoes the clip or the gate, hence the setting. A tie close = SMA counts as not below and ends the run. The cap binds only on a run longer than `max_bars` bars. "signed" is continuous in the closes except where the run ends, where the weight jumps back to 1. On 1d bars the wished settings give the 10-day return in percent, discounted as a run of closes under the 200-day SMA ages past 20 days. No `scaling_factor`: scale it with transforms |

```python class
class RiseTimesBelowAverageRunYouthComponent(SubStrategyComponent):
    """
    A rise weighted by the youth of the close's run under its simple moving average, on every bar:

        R = close[t] / close[t - rise_period] - 1
        n = number of consecutive bars i ending at t (bar t included) with
            close[i] < mean(close[i - ma_period + 1 .. i]), capped at max_bars
        form = "rise" (default): max(0, R) x 100 x 1 / (1 + n - min_run) when n >= min_run, else 0
        form = "signed":         R x 100 x 1 / (1 + max(0, n - min_run))

    Range and sign:
    - "rise": 0 and up, never negative. It is 0 when R <= 0 or when n < min_run.
    - "signed": -100 and up, signed like R. Its weight is 1 while n <= min_run and shrinks smoothly toward
      1 / (1 + max_bars - min_run) as the run ages past min_run.
    - Both grow with a rise.
    - A tie close = SMA counts as not below and ends the run.

    Warm-up: max(ma_period + max_bars - 1, rise_period + 1) rows, bar t included.

    NaN: a NaN close among the warm-up rows gives NaN, and so does a close not above 0 there.

    Building raises for rise_period < 1, ma_period < 2, min_run < 1, max_bars < min_run, or a form other than
    "rise" or "signed". form "rise" is the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(ma_period + max_bars - 1,
    rise_period + 1) rows of data, ending at bar t (the last row); each SMA ends at its own bar i <= t.
    """

    def __init__(self, name="RiseTimesBelowAverageRunYouth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.rise_period = int(self.parameters.get("rise_period", 5))
        self.ma_period = int(self.parameters.get("ma_period", 200))
        self.min_run = int(self.parameters.get("min_run", 20))
        self.max_bars = int(self.parameters.get("max_bars", 365))
        self.form = self.parameters.get("form", "rise")
        if self.rise_period < 1:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: rise_period must be >= 1, got {self.rise_period}")
        if self.ma_period < 2:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: ma_period must be >= 2, got {self.ma_period}")
        if self.min_run < 1:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: min_run must be >= 1, got {self.min_run}")
        if self.max_bars < self.min_run:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: max_bars must be >= min_run, got {self.max_bars}")
        if self.form not in ("rise", "signed"):
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: form must be 'rise' or 'signed', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        w = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-w:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        L = len(c)
        m = self.ma_period
        n = 0
        for k in range(self.max_bars):
            i = L - 1 - k
            sma = float(c[i - m + 1:i + 1].mean())
            if c[i] < sma:
                n += 1
            else:
                break
        R = float(c[-1] / c[-1 - self.rise_period] - 1.0)
        if self.form == "rise":
            if n < self.min_run:
                val = 0.0
            else:
                val = max(0.0, R) * 100.0 / (1.0 + n - self.min_run)
        else:
            val = R * 100.0 / (1.0 + max(0, n - self.min_run))
        self._raw_value = float(val)
        self.confidence = 1.0
        self.debug_info = {"return": R, "run_below_sma": n, "form": self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.ma_period + self.max_bars - 1, self.rise_period + 1)
```

```python hand
def hand(df, params):
    rp = int(params.get("rise_period", 5))
    ma = int(params.get("ma_period", 200))
    mr = int(params.get("min_run", 20))
    mb = int(params.get("max_bars", 365))
    form = params.get("form", "rise")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(ma + mb - 1, rp + 1)
    for x in c[t - need + 1:]:
        if x != x or not x > 0:
            return float("nan")
    # length of the current run of closes below their own SMA, capped at mb
    n = 0
    i = t
    while n < mb:
        total = 0.0
        for j in range(i - ma + 1, i + 1):
            total = total + c[j]
        sma = total / ma
        if c[i] < sma:
            n = n + 1
            i = i - 1
        else:
            break
    r = c[t] / c[t - rp] - 1.0
    if form == "rise":
        if n < mr:
            return 0.0
        return max(0.0, r) * 100.0 / (1.0 + n - mr)
    a = n - mr if n > mr else 0
    return r * 100.0 / (1.0 + a)
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the rise_period-bar return in percent (signed with form=signed:+1, clipped and gated by min_run with form=rise), weighted by 1/(1+bars the run of closes under the SMA has lasted beyond min_run)"}

checks:
RiseTimesBelowAverageRunYouthComponent: every check passed
the bot's suite: = 1826 passed, 16 skipped, 75 deselected, 97237 warnings in 518.80s (0:08:38) ==
