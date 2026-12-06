# MovingAverageDistanceComponent: loop20261203b_r03_run | 102-01_closeness-to-mean-in-swings_1d | SmaProximityInUsualMoves

## attempt 1

answer: built
class: MovingAverageDistanceComponent
settings: {"period": 200, "average": "sma", "base": "usual_moves", "vol_period": 30, "form": "above_proximity"}
reason: `MovingAverageDistanceComponent` (`period` 200, `average` "sma", `base` "usual_moves", `vol_period` 30) already computes the distance from the 200-day SMA in usual 30-day moves. No config step gives 1 / (1 + max(0, x)), so the class gains a `form` setting: "above_proximity" gives the wished bounded nearness. The default "distance" keeps today's output exactly.

table: Directional components
row: | `MovingAverageDistanceComponent` | `period` (50), `average` ("sma"), `base` ("percent"), `vol_period` (20), `form` ("distance") | MA is the simple mean of the last `period` closes, bar t included (`average` "sma"), or their EMA with `span` = `period`, adjust=False (`average` "ema"). `base` "percent": x = (close[t] − MA) / MA x 100. `base` "usual_moves": x = (close[t] − MA) / MA / s, where s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t, bar t's included; x = 0 when s = 0. `form` "distance": x. `form` "above_proximity": 1 / (1 + max(0, x)). With `period` 200, "sma", "usual_moves", `vol_period` 30, "above_proximity": 1 / (1 + max(0, (close[t] − SMA200) / SMA200 / s30)) | "distance": unbounded, signed; positive above the average, negative below, 0 at it; with "usual_moves" its size is the distance in usual one-bar moves. "above_proximity": above 0, up to 1, never negative, no direction; 1 at or below the average, shrinking toward 0 as the close rises further above it, growing smoothly as it nears the average from above | graded | "distance": percent, or usual one-bar moves with "usual_moves". "above_proximity": dimensionless (proximity, 0 to 1) | `period` with "percent" (50); max(`period`, `vol_period` + 1) with "usual_moves" (200 at the wished settings) | closes only. An SMA window holding a NaN close, or a NaN latest close, gives NaN. With "usual_moves", a NaN close among the last `vol_period` + 1 rows also gives NaN, and so does a close not above 0 there (never on real bars). s = 0 (a flat return window, never on real bars) gives x = 0, so "above_proximity" reads 1. These settings raise when the component is built: `period` below 2, an unknown `average`, `base` other than "percent" or "usual_moves", `vol_period` below 2, `form` other than "distance" or "above_proximity" | stateless. `form` "distance" (default) is the original output, unchanged, with every `base` and `average`. "above_proximity" is 1 / (1 + the distance above the average), which no config step gives, hence the setting. It is continuous in the closes, and flat at 1 below the average. No lag: the average includes the current close. With `average` "ema", "percent" and "distance" it equals `MacroTrendFilterComponent` at `scaling_factor` 1. On 1d bars the wished settings give how near a close above its 200-day SMA is to it, in usual 30-day daily moves. No `scaling_factor`: scale it with transforms |

```python class
class MovingAverageDistanceComponent(SubStrategyComponent):
    """
    Distance of the close from its moving average, on every bar:

        MA = mean(close[t-period+1 .. t])                     (average "sma", bar t included)
           = EMA(close, span=period, adjust=False) at bar t   (average "ema")
        base "percent":     x = (close[t] - MA) / MA x 100
        base "usual_moves": x = (close[t] - MA) / MA / s,
                            s = std (ddof 1) of close[j] / close[j-1] - 1, j = t-vol_period+1 .. t;
                            x = 0 when s = 0
        form "distance" (default):  raw_value = x
        form "above_proximity":     raw_value = 1 / (1 + max(0, x))

    Range and sign: "distance" is unbounded and signed: positive above the average, negative below it, 0 at it.
    "above_proximity" is above 0 and up to 1, never negative, with no direction. It is 1 at or below the average
    and shrinks toward 0 as the close rises above it.
    Warm-up: period rows ("percent"); max(period, vol_period + 1) rows ("usual_moves"), bar t included.
    NaN: an SMA window holding a NaN close, or a NaN latest close, gives NaN. With "usual_moves", a NaN close or
    a close not above 0 among the last vol_period + 1 rows gives NaN. Interior NaN closes are skipped by the
    EWM ("ema").
    The defaults (form "distance") are the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the rows up to and including bar t (the last row of
    data): the last `period` closes (or the EWM over the window up to bar t) and the last vol_period + 1 closes.
    """

    def __init__(self, name="MovingAverageDistance", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 50))
        if self.period < 2:
            raise ValueError(f"MovingAverageDistanceComponent: period must be >= 2, got {self.period}")
        self.average = self.parameters.get("average", "sma")
        if self.average not in ("sma", "ema"):
            raise ValueError(f"MovingAverageDistanceComponent: average must be 'sma' or 'ema', got {self.average!r}")
        self.base = self.parameters.get("base", "percent")
        if self.base not in ("percent", "usual_moves"):
            raise ValueError(
                f"MovingAverageDistanceComponent: base must be 'percent' or 'usual_moves', got {self.base!r}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"MovingAverageDistanceComponent: vol_period must be >= 2, got {self.vol_period}")
        self.form = self.parameters.get("form", "distance")
        if self.form not in ("distance", "above_proximity"):
            raise ValueError(
                f"MovingAverageDistanceComponent: form must be 'distance' or 'above_proximity', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data["close"].astype(float)
        c = float(closes.iloc[-1])
        self.confidence = 1.0
        if np.isnan(c):
            self._raw_value = float("nan")
            return
        if self.average == "sma":
            win = closes.iloc[-self.period:]
            if win.isna().any():
                self._raw_value = float("nan")
                return
            ma = float(win.mean())
        else:
            ma = float(closes.ewm(span=self.period, adjust=False).mean().iloc[-1])
        if np.isnan(ma):
            self._raw_value = float("nan")
            return
        if self.base == "percent":
            x = (c - ma) / ma * 100.0
            s = None
        else:
            tail = closes.iloc[-(self.vol_period + 1):].to_numpy(dtype=float)
            if np.isnan(tail).any() or (tail <= 0).any():
                self._raw_value = float("nan")
                return
            r = tail[1:] / tail[:-1] - 1.0
            s = float(np.std(r, ddof=1))
            x = 0.0 if s == 0 else (c - ma) / ma / s
        if self.form == "above_proximity":
            self._raw_value = float(1.0 / (1.0 + max(0.0, x)))
        else:
            self._raw_value = float(x)
        self.debug_info = {"ma": ma, "std": s, "distance": x, "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "usual_moves":
            return max(self.period, self.vol_period + 1)
        return self.period
```

```python hand
def hand(df, params):
    import math
    n = int(params.get("period", 50))
    avg = params.get("average", "sma")
    base = params.get("base", "percent")
    vp = int(params.get("vol_period", 20))
    form = params.get("form", "distance")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    last = c[t]
    if last != last:
        return float("nan")
    if avg == "sma":
        total = 0.0
        for k in range(n):
            v = c[t - k]
            if v != v:
                return float("nan")
            total = total + v
        ma = total / n
    else:
        a = 2.0 / (n + 1.0)
        e = None
        gap = 0
        for v in c:
            if v != v:
                if e is not None:
                    gap = gap + 1
                continue
            if e is None:
                e = v
                gap = 0
                continue
            w_old = (1.0 - a) ** (gap + 1)
            e = (w_old * e + a * v) / (w_old + a)
            gap = 0
        ma = e
    if base == "percent":
        x = (last - ma) / ma * 100.0
    else:
        rets = []
        for j in range(t - vp + 1, t + 1):
            p0 = c[j - 1]
            p1 = c[j]
            if p0 != p0 or p1 != p1 or not p0 > 0 or not p1 > 0:
                return float("nan")
            rets.append(p1 / p0 - 1.0)
        m = sum(rets) / len(rets)
        var = 0.0
        for r in rets:
            var = var + (r - m) ** 2
        s = math.sqrt(var / (len(rets) - 1))
        x = 0.0 if s == 0 else (last - ma) / ma / s
    if form == "above_proximity":
        d = x if x > 0 else 0.0
        return 1.0 / (1.0 + d)
    return x
```

classing: {"information": "price", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "nearness of a close above its 200-day SMA to it, 1/(1+distance in usual 30-day moves), 1 at or below the mean; form=distance:level,+1"}

checks:
the bot's suite fails:
rsion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    return str(pd.Timestamp("2024-04-01") + pd.Timedelta(hours=int(i)))

tests/test_gap_detection_bit_identical.py::test_middle_tier_recovery_after_required_bars
tests/test_gap_detection_bit_identical.py::test_middle_tier_recovery_after_required_bars
tests/test_gap_detection_bit_identical.py::test_middle_tier_recovery_after_required_bars
tests/test_gap_detection_bit_identical.py::test_middle_tier_recovery_after_required_bars
tests/test_gap_detection_bit_identical.py::test_middle_tier_recovery_after_required_bars
tests/test_gap_detection_bit_identical.py::test_middle_tier_recovery_after_required_bars
  /home/user/trading-bot/trading-bot/tests/test_gap_detection_bit_identical.py:239: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    pd.Timestamp("2024-01-01 04:00:00") + pd.Timedelta(hours=h) for h in range(1, 7)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_ma_distance_and_macd_histogram.py::test_distance_bad_params_raise[params0-average must be one of]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
= 1 failed, 1004 passed, 8 skipped, 75 deselected, 2124 warnings in 157.70s (0:02:37) =


## attempt 2

answer: built
class: MovingAverageDistanceComponent
settings: {"period": 200, "average": "sma", "base": "usual_moves", "vol_period": 30, "form": "proximity"}
reason: `MovingAverageDistanceComponent` (`period` 200, "sma", "usual_moves", `vol_period` 30) already computes D before the clip at 0. No config step gives 1 / (1 + max(0, D)), so the class is written again with a `form` setting. Its default "distance" keeps today's output, and every original error message is kept word for word.
table: Directional components
row: | `MovingAverageDistanceComponent` | `period` (50), `average` ("sma"), `base` ("percent"), `vol_period` (20), `form` ("distance") | MA is the simple mean of the last `period` closes, bar t included (`average` "sma"), or their EMA with `span` = `period`, adjust=False (`average` "ema"). `base` "percent": d = (close[t] − MA) / MA x 100. `base` "usual_moves": d = (close[t] − MA) / MA / s, where s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t, bar t's included; d = 0 when s = 0. `form` "distance": d. `form` "proximity": 1 / (1 + max(0, d)). With `period` 200, "sma", "usual_moves", `vol_period` 30, "proximity": 1 / (1 + max(0, (close[t] − SMA200) / SMA200 / s30)) | "distance": unbounded, signed; positive above the average, negative below, 0 at it. "proximity": above 0, up to 1, never negative. It is 1 at or below the average and shrinks toward 0 as the close rises above it, so it grows as a close above the average nears it | graded | "distance": percent, or usual one-bar moves. "proximity": dimensionless (0 to 1) | `period` with "percent" (50); max(`period`, `vol_period` + 1) with "usual_moves" (200 at the wished settings) | closes only. An SMA window holding a NaN close, or a NaN latest close, gives NaN. With "usual_moves", a NaN close among the last `vol_period` + 1 rows also gives NaN, and so does a close not above 0 there (never on real bars). s = 0 (a flat return window, never on real bars) gives d = 0, so "proximity" reads 1. These settings raise when the component is built: `period` below 2, an unknown `average`, `base` other than "percent" or "usual_moves", `vol_period` below 2, `form` other than "distance" or "proximity" | stateless. `form` "distance" (default) is the original output, unchanged. "proximity" is 1 / (1 + the distance above the average); no config step gives 1 / (1 + x) or the clip inside it, hence the setting. It is continuous in the closes and flat at 1 below the average. On 1d bars the wished settings give the nearness of a close above its 200-day SMA, in usual 30-day daily moves. No `scaling_factor`: scale it with transforms |

```python class
class MovingAverageDistanceComponent(SubStrategyComponent):
    """
    Distance of the close from its moving average, on every bar:

        MA = mean(close[t-period+1 .. t])                 (average "sma", bar t included)
        MA = EMA(close, span=period, adjust=False)[t]     (average "ema")
        base "percent":      d = (close[t] - MA) / MA x 100
        base "usual_moves":  d = (close[t] - MA) / MA / s,
                             s = std (ddof 1) of close[j] / close[j-1] - 1, j = t-vol_period+1 .. t; d = 0 when s = 0
        form "distance" (default): raw_value = d
        form "proximity":          raw_value = 1 / (1 + max(0, d))

    With period 200, "sma", "usual_moves", vol_period 30 and "proximity", the output is
    1 / (1 + max(0, (close[t] - SMA200) / SMA200 / s30)).
    Range: "distance" is unbounded and signed (positive above the average). "proximity" is above 0 and up to 1:
    1 at or below the average, shrinking toward 0 as the close rises above it.
    Warm-up: period ("percent"), max(period, vol_period + 1) ("usual_moves").
    NaN: an SMA window holding a NaN close, or a NaN latest close, gives NaN. With "usual_moves", a NaN close or a
    close not above 0 among the last vol_period + 1 rows gives NaN. An MA of 0 gives NaN (never on real bars).
    The defaults (form "distance") give the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the rows up to and including bar t (the last row of
    data): the last period closes (or the EMA over the rows given) and the last vol_period + 1 closes.
    """

    def __init__(self, name="MovingAverageDistance", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 50))
        if self.period < 2:
            raise ValueError(f"MovingAverageDistanceComponent: period must be >= 2, got {self.period}")
        self.average = self.parameters.get("average", "sma")
        if self.average not in ("sma", "ema"):
            raise ValueError(
                f"MovingAverageDistanceComponent: average must be one of ('sma', 'ema'), got {self.average!r}")
        self.base = self.parameters.get("base", "percent")
        if self.base not in ("percent", "usual_moves"):
            raise ValueError(
                f"MovingAverageDistanceComponent: base must be one of ('percent', 'usual_moves'), got {self.base!r}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"MovingAverageDistanceComponent: vol_period must be >= 2, got {self.vol_period}")
        self.form = self.parameters.get("form", "distance")
        if self.form not in ("distance", "proximity"):
            raise ValueError(
                f"MovingAverageDistanceComponent: form must be one of ('distance', 'proximity'), got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float)
        c = float(close.iloc[-1])
        if self.average == "sma":
            w = close.iloc[-self.period:]
            ma = float("nan") if w.isna().any() else float(w.mean())
        else:
            ma = float(close.ewm(span=self.period, adjust=False).mean().iloc[-1])
        if np.isnan(c) or np.isnan(ma) or ma == 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        frac = (c - ma) / ma
        if self.base == "percent":
            d = frac * 100.0
        else:
            cl = close.iloc[-(self.vol_period + 1):].to_numpy(dtype=float)
            if np.isnan(cl).any() or (cl <= 0).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            r = cl[1:] / cl[:-1] - 1.0
            s = float(np.std(r, ddof=1))
            d = 0.0 if s == 0 else frac / s
        if self.form == "proximity":
            self._raw_value = float(1.0 / (1.0 + max(0.0, d)))
        else:
            self._raw_value = float(d)
        self.confidence = 1.0
        self.debug_info = {'ma': ma, 'distance': d, 'form': self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "usual_moves":
            return max(self.period, self.vol_period + 1)
        return self.period
```

```python hand
def hand(df, params):
    import math
    n = int(params.get("period", 50))
    avg = params.get("average", "sma")
    base = params.get("base", "percent")
    vp = int(params.get("vol_period", 20))
    form = params.get("form", "distance")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    if c[t] != c[t]:
        return float("nan")
    if avg == "sma":
        total = 0.0
        for k in range(n):
            x = c[t - k]
            if x != x:
                return float("nan")
            total += x
        ma = total / n
    else:
        alpha = 2.0 / (n + 1.0)
        ma = c[0]
        for i in range(1, len(c)):
            ma = alpha * c[i] + (1.0 - alpha) * ma
    if ma != ma or ma == 0:
        return float("nan")
    frac = (c[t] - ma) / ma
    if base == "percent":
        d = frac * 100.0
    else:
        rets = []
        for j in range(t - vp + 1, t + 1):
            a, b = c[j - 1], c[j]
            if a != a or b != b or a <= 0 or b <= 0:
                return float("nan")
            rets.append(b / a - 1.0)
        m = sum(rets) / len(rets)
        var = 0.0
        for r in rets:
            var += (r - m) ** 2
        s = math.sqrt(var / (len(rets) - 1))
        d = 0.0 if s == 0 else frac / s
    if form == "proximity":
        return 1.0 / (1.0 + max(0.0, d))
    return d
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "nearness of a close above its 200-day SMA, the distance counted in usual 30-day one-bar moves, as 1 / (1 + distance); form=distance:+1"}

checks:
MovingAverageDistanceComponent: every check passed
the bot's suite: = 1699 passed, 16 skipped, 75 deselected, 95636 warnings in 191.72s (0:03:11) ==
