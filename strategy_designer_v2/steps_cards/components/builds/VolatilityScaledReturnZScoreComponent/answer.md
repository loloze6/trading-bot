# VolatilityScaledReturnZScoreComponent: loop20261206_r02_run | 107-03.e1.e1.e1_swing-scaled-climb-above-own-range_1d | SwingScaledReturnZScore

## attempt 1

answer: built
class: VolatilityScaledReturnComponent
settings: {"period": 20, "vol_period": 20, "z_window": 60}
reason: `VolatilityScaledReturnComponent` (`period` 20, `vol_period` 20) computes x(i), the 20-day return in usual swings, but nothing gives that value against its own 60-bar mean and standard deviation. A z-score is the same measure against another base, so it becomes a new setting `z_window` on that class; its default (none) keeps today's output exactly.

table: Directional components
row: | `VolatilityScaledReturnComponent` | `period` (1), `vol_period` (20), `lag` (0), `vol_lookback` (1), `z_window` (none) | x(i) = (close[i] / close[i-`period`] - 1) / (m(i) x sqrt(`period`)), where m(i) = mean(s(i-`vol_lookback`+1) .. s(i)) and s(j) = std (ddof 1) of the `vol_period` one-bar returns close[k] / close[k-1] - 1 ending at bar j, that bar's included. x(i) = 0 when m(i) = 0. With e = t-`lag`: `z_window` none gives x(e). `z_window` W gives (x(e) - mean(x(e-W+1) .. x(e))) / std (ddof 1) of the same W values, and 0 when that std is 0. With `period` 20, `vol_period` 20, `z_window` 60: the z-score of the swing-scaled 20-bar return over bars t-59 .. t | unbounded, signed; about +1 for a rise of one usual move. With `z_window` W it is a z-score of at most (W-1)/sqrt(W) in size (7.62 at 60): positive and growing as x(e) rises above its W-bar mean, negative below it | graded | usual moves (with `z_window`: standard deviations of x) | max(`period` + 1, `vol_period` + `vol_lookback`) + `lag` (21), plus `z_window` - 1 when set (80 at the wished settings) | closes. A NaN close among the warmup rows ending at bar t-`lag` gives NaN. m = 0 (flat return windows) gives x = 0. A flat x window gives 0 (never on real bars). These settings raise when the component is built: `period` below 1, `vol_period` below 2, `lag` below 0, `vol_lookback` below 1, `z_window` set and not an integer >= 2 | stateless. `z_window` none (default) is the original output, unchanged. The z-score window includes x(e) itself, and every x in it uses only bars up to e. No config step gives a z-score over a fixed window of bars (the `zscore` transform reads the engine's history), hence the setting. On 1d bars the wished settings give the 20-day return in usual 20-day swings against its own two-month mean, in standard deviations. No `scaling_factor`: scale it with transforms |

```python class
class VolatilityScaledReturnComponent(SubStrategyComponent):
    """
    A return counted in usual moves, optionally as a z-score against its own recent values.

        s(j) = std (ddof 1) of the vol_period one-bar returns close[k] / close[k-1] - 1, k = j-vol_period+1 .. j
        m(i) = mean(s(i-vol_lookback+1) .. s(i))            (vol_lookback 1: m(i) = s(i))
        x(i) = (close[i] / close[i-period] - 1) / (m(i) x sqrt(period)),  x(i) = 0 when m(i) = 0
        e = t - lag
        z_window none (default): raw_value = x(e)      (the original output, unchanged)
        z_window W:              raw_value = (x(e) - mean(x(e-W+1..e))) / std_ddof1(x(e-W+1..e)), 0 when that std is 0

    Range & sign: unbounded, signed, positive after a rise. With z_window W it is a z-score, at most (W-1)/sqrt(W)
    in size, positive when x(e) sits above its W-bar mean.
    Warm-up: max(period + 1, vol_period + vol_lookback) + lag rows, plus z_window - 1 when z_window is set.
    NaN: a NaN close among the rows read gives NaN. m = 0 gives x = 0, and a flat x window gives 0.
    Building raises for period < 1, vol_period < 2, lag < 0, vol_lookback < 1, or z_window set and not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of rows up to bar t - lag (the last row of data is bar t);
    each x(i) uses closes up to bar i <= e, and the z-score window ends at e.
    """

    def __init__(self, name="VolScaledReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 1))
        self.vol_period = int(self.parameters.get("vol_period", 20))
        self.lag = int(self.parameters.get("lag", 0))
        self.vol_lookback = int(self.parameters.get("vol_lookback", 1))
        if self.period < 1:
            raise ValueError(f"VolatilityScaledReturnComponent: period must be >= 1, got {self.period}")
        if self.vol_period < 2:
            raise ValueError(f"VolatilityScaledReturnComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.lag < 0:
            raise ValueError(f"VolatilityScaledReturnComponent: lag must be >= 0, got {self.lag}")
        if self.vol_lookback < 1:
            raise ValueError(f"VolatilityScaledReturnComponent: vol_lookback must be >= 1, got {self.vol_lookback}")
        zw = self.parameters.get("z_window", None)
        if zw is not None:
            if isinstance(zw, bool):
                raise ValueError(f"VolatilityScaledReturnComponent: z_window must be an integer >= 2, got {zw!r}")
            try:
                zi = int(zw)
            except (TypeError, ValueError):
                raise ValueError(f"VolatilityScaledReturnComponent: z_window must be an integer >= 2, got {zw!r}")
            if zi != zw or zi < 2:
                raise ValueError(f"VolatilityScaledReturnComponent: z_window must be an integer >= 2, got {zw!r}")
            zw = zi
        self.z_window = zw
        self._raw_value = 0.0

    def _x_at(self, c, i):
        p, vp, vl = self.period, self.vol_period, self.vol_lookback
        r = c[i] / c[i - p] - 1.0
        stds = []
        for k in range(vl):
            j = i - k
            seg = c[j - vp:j + 1]
            rets = seg[1:] / seg[:-1] - 1.0
            stds.append(float(np.std(rets, ddof=1)))
        m = float(np.mean(stds))
        if np.isnan(m) or np.isnan(r):
            return float("nan")
        if m == 0.0:
            return 0.0
        return float(r / (m * np.sqrt(p)))

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()
        n = len(c)
        e = n - 1 - self.lag
        w = 1 if self.z_window is None else self.z_window
        span = max(self.period + 1, self.vol_period + self.vol_lookback) + w - 1
        region = c[e - span + 1:e + 1]
        if np.isnan(region).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        xs = [self._x_at(c, i) for i in range(e - w + 1, e + 1)]
        if any(np.isnan(v) for v in xs):
            self._raw_value = float("nan")
        elif self.z_window is None:
            self._raw_value = float(xs[-1])
        else:
            arr = np.asarray(xs, dtype=float)
            sd = float(np.std(arr, ddof=1))
            if sd == 0.0:
                self._raw_value = 0.0
            else:
                self._raw_value = float((arr[-1] - arr.mean()) / sd)
        self.confidence = 1.0
        self.debug_info = {"x_latest": xs[-1], "z_window": self.z_window}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        base = max(self.period + 1, self.vol_period + self.vol_lookback) + self.lag
        if self.z_window is not None:
            base += self.z_window - 1
        return base
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 1))
    vp = int(params.get("vol_period", 20))
    lag = int(params.get("lag", 0))
    vl = int(params.get("vol_lookback", 1))
    zw = params.get("z_window", None)
    c = [float(v) for v in list(df["close"])]
    e = len(c) - 1 - lag
    W = 1 if zw is None else int(zw)
    span = max(p + 1, vp + vl) + W - 1
    for k in range(e - span + 1, e + 1):
        if c[k] != c[k]:
            return float("nan")

    def std1(xs):
        mu = sum(xs) / len(xs)
        acc = 0.0
        for v in xs:
            acc += (v - mu) * (v - mu)
        return math.sqrt(acc / (len(xs) - 1))

    def s_at(j):
        rets = []
        for k in range(j - vp + 1, j + 1):
            rets.append(c[k] / c[k - 1] - 1.0)
        return std1(rets)

    def x_at(i):
        ss = [s_at(i - k) for k in range(vl)]
        m = sum(ss) / len(ss)
        if m == 0.0:
            return 0.0
        return (c[i] / c[i - p] - 1.0) / (m * math.sqrt(p))

    if zw is None:
        return x_at(e)
    xs = [x_at(i) for i in range(e - W + 1, e + 1)]
    sd = std1(xs)
    if sd == 0.0:
        return 0.0
    mu = sum(xs) / len(xs)
    return (xs[-1] - mu) / sd
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "the period-bar return in usual one-bar swings, optionally as a z-score against its own last z_window values"}

checks:
the bot's suite fails:
gap
tests/test_rolling_buffer_reindex.py::test_rolling_window_correctly_shrinks_across_an_unfilled_large_gap
tests/test_rolling_buffer_reindex.py::test_rolling_window_correctly_shrinks_across_an_unfilled_large_gap
tests/test_rolling_buffer_reindex.py::test_rolling_window_correctly_shrinks_across_an_unfilled_large_gap
tests/test_rolling_buffer_reindex.py::test_rolling_window_correctly_shrinks_across_an_unfilled_large_gap
tests/test_rolling_buffer_reindex.py::test_rolling_window_correctly_shrinks_across_an_unfilled_large_gap
tests/test_rolling_buffer_reindex.py::test_rolling_window_correctly_shrinks_across_an_unfilled_large_gap
  /home/user/trading-bot/trading-bot/tests/test_rolling_buffer_reindex.py:104: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    gap_row_positions = [df.index[df["timestamp"] == ts[-1] + pd.Timedelta(hours=h)][0] for h in range(1, 10)]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_trailing_return_stds.py::test_same_values_every_bar[VolatilityScaledReturnComponent-params0-<lambda>-mean_std-<lambda>]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
= 1 failed, 1582 passed, 13 skipped, 75 deselected, 95635 warnings in 206.98s (0:03:26) =


## attempt 2

answer: built
class: VolatilityScaledReturnZScoreComponent
settings: {"period": 20, "vol_period": 20, "z_window": 60}
reason: No component gives the z-score of the swing-scaled return against its own recent values. `VolatilityScaledReturnComponent` gives x(t) only, and no config step gives a fixed-window z-score as a raw value that a rule or forecast reads. This is a new class, so `VolatilityScaledReturnComponent` stays untouched (the earlier attempt changed it and broke its own test).

table: Directional components
row: | `VolatilityScaledReturnZScoreComponent` | `period` (20), `vol_period` (20), `z_window` (60) | (x(t) − mean(x(t-`z_window`+1) .. x(t))) / std (ddof 1) of the same `z_window` values. x(i) = (close[i] / close[i-`period`] − 1) / (s(i) x sqrt(`period`)), and x(i) = 0 when s(i) = 0. s(i) is the std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = i-`vol_period`+1 .. i. The output is 0 when the std of x is 0. At the defaults: x over bars t-59 .. t | signed, abs at most (`z_window` − 1) / sqrt(`z_window`) (7.62 at the defaults), because x(t) is in its own window. 0 when the swing-scaled return equals its window mean, positive and growing as it rises above that mean, negative below it | graded | z-score (of usual `period`-bar moves) | `z_window` + max(`period`, `vol_period`) (80) | closes only (last (warmup) rows). A NaN close among them gives NaN, and so does a close not above 0 there (never on real bars). s(i) = 0 gives x(i) = 0, and a flat x window gives 0 (never on real bars). These settings raise when the component is built: `period` < 1, `vol_period` < 2, `z_window` < 2 | stateless. x(i) is `VolatilityScaledReturnComponent` (`period`, `vol_period`) on bar i. The window mean and std include x(t). Continuous in the closes. On 1d bars the defaults give the swing-scaled 20-day return against its mean over the last 60 days, in its own standard deviations. `negate` gives the fade reading. No `scaling_factor`: scale it with transforms |

```python class
class VolatilityScaledReturnZScoreComponent(SubStrategyComponent):
    """
    z-score of the volatility-scaled return against its own recent values, on every bar:

        r[j] = close[j] / close[j-1] - 1
        s(i) = std (ddof 1) of r[j], j = i-vol_period+1 .. i
        x(i) = (close[i] / close[i-period] - 1) / (s(i) x sqrt(period)); x(i) = 0 when s(i) = 0
        X    = x(t-z_window+1) .. x(t)
        raw_value = (x(t) - mean(X)) / std(X, ddof 1); 0 when std(X) = 0

    x(i) is VolatilityScaledReturnComponent (period, vol_period) on bar i.
    At the defaults (20, 20, 60): the swing-scaled 20-bar return against its mean over bars t-59 .. t.
    Range and sign: signed, abs at most (z_window - 1) / sqrt(z_window) (7.62 at the defaults), because
    x(t) lies in its own window. Positive as the scaled return rises above its window mean.
    Warm-up: z_window + max(period, vol_period) rows (80), bar t included.
    NaN: a NaN close, or a close not above 0, among the rows read gives NaN.
    Building the component raises for period < 1, vol_period < 2 or z_window < 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last z_window + max(period, vol_period)
    rows of data, which end at bar t (the last row); no later row exists in the data it is given.
    """

    def __init__(self, name="VolScaledReturnZ", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        self.vol_period = int(self.parameters.get("vol_period", 20))
        self.z_window = int(self.parameters.get("z_window", 60))
        if self.period < 1:
            raise ValueError(f"VolatilityScaledReturnZScoreComponent: period must be >= 1, got {self.period}")
        if self.vol_period < 2:
            raise ValueError(f"VolatilityScaledReturnZScoreComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.z_window < 2:
            raise ValueError(f"VolatilityScaledReturnZScoreComponent: z_window must be >= 2, got {self.z_window}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        w = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(w).any() or not (w > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = len(w) - 1
        root = float(np.sqrt(self.period))
        xs = []
        for k in range(self.z_window):
            i = t - self.z_window + 1 + k
            ret = w[i] / w[i - self.period] - 1.0
            r = w[i - self.vol_period + 1:i + 1] / w[i - self.vol_period:i] - 1.0
            s = float(np.std(r, ddof=1))
            xs.append(0.0 if s == 0 else float(ret / (s * root)))
        xs = np.array(xs, dtype=float)
        m = float(np.mean(xs))
        sd = float(np.std(xs, ddof=1))
        self._raw_value = 0.0 if sd == 0 else float((xs[-1] - m) / sd)
        self.confidence = 1.0
        self.debug_info = {"x_t": float(xs[-1]), "x_mean": m, "x_std": sd}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.z_window + max(self.period, self.vol_period)
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 20))
    vp = int(params.get("vol_period", 20))
    zw = int(params.get("z_window", 60))
    c = [float(v) for v in list(df["close"])]
    t = len(c) - 1
    need = zw + max(p, vp)
    rows = c[t - need + 1:]
    for v in rows:
        if v != v or not v > 0:
            return float("nan")

    def std1(xs):
        n = len(xs)
        mu = sum(xs) / n
        acc = 0.0
        for v in xs:
            acc += (v - mu) ** 2
        return math.sqrt(acc / (n - 1))

    def x_at(i):
        rets = []
        for j in range(i - vp + 1, i + 1):
            rets.append(c[j] / c[j - 1] - 1.0)
        s = std1(rets)
        if s == 0:
            return 0.0
        return (c[i] / c[i - p] - 1.0) / (s * math.sqrt(p))

    xs = [x_at(i) for i in range(t - zw + 1, t + 1)]
    mu = sum(xs) / len(xs)
    sd = std1(xs)
    if sd == 0:
        return 0.0
    return (xs[-1] - mu) / sd
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "the z-score over 60 bars of the 20-bar return in usual 20-bar swings, positive as the scaled climb rises above its recent mean"}

checks:
VolatilityScaledReturnZScoreComponent: every check passed
the bot's suite: = 1723 passed, 16 skipped, 75 deselected, 95636 warnings in 218.43s (0:03:38) ==
