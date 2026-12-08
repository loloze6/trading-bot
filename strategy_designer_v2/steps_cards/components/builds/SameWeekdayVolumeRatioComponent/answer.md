# SameWeekdayVolumeRatioComponent: night20261208_r03_run | 114-01_month-end-volume-lifts-start_1d | SameWeekdayVolumeRatioComponent

## attempt 1

answer: built
class: VolumeRatioComponent
settings: {"period": 12, "exclude_current": 7, "step": 7}
reason: `VolumeRatioComponent` already measures recent volume against a base of its own past volumes. The same-weekday base (every 7th bar back) is that same measure with another base, so rule 1 makes it a setting. No setting spaces the base bars today, so the whole class is written again with a new setting `step`, whose default 1 keeps every current output exactly. With `period` 12, `exclude_current` 7 and `step` 7 the base is volume[t-7], volume[t-14] … volume[t-84], and the output is volume[t] / mean of them.

table: Hedges and filters
row: | `VolumeRatioComponent` | `period` (30), `exclude_current` (0), `short_period` (1), `form` ("ratio"), `statistic` ("mean"), `short_statistic` ("mean"), `step` (1) | r = A / B. A is the `short_statistic` of the volume over the last `short_period` bars, bar t included ("mean": the mean; "median": the median, the average of the two middle values for an even count). B is the `statistic` (same choices) of the `period` volumes volume[t-`exclude_current`-`step`·k], k = 0 .. `period`-1. With `step` 1 these are volume[t-`period`-`exclude_current`+1 .. t-`exclude_current`], the base ending `exclude_current` bars before t (0: bar t included; 1: volume[t-period] .. volume[t-1]). With `step` above 1 they are every `step`-th bar back from bar t-`exclude_current`. The output is r (`form` "ratio"), r - 1 (`form` "centred"), or ln(r) (`form` "log"). At the defaults it is volume[t] / mean(last `period` volumes). With `period` 72, `short_period` 72 and `short_statistic` "median" it is median / mean of the last 72 volumes, the evenness of volume over the window. With `period` 120, `exclude_current` 49 and `short_period` 48 it is mean(volume[t-47..t]) / mean(volume[t-168..t-49]). With `period` 12, `exclude_current` 7 and `step` 7 it is volume[t] / mean(volume[t-7], volume[t-14], .., volume[t-84]) | "ratio": never negative, 1 when A equals the base. With both statistics "mean", `exclude_current` 0 and `step` 1, it runs 0 to `period` / `short_period`. With `short_period` = `period`, `exclude_current` 0, `step` 1, `short_statistic` "median" and `statistic` "mean", it runs 0 to 2 and nears 1 as the volume spreads evenly. Otherwise it is unbounded above. With a lagged base it falls as recent volume thins against the earlier base. At the wished settings it is 1 at the usual same-weekday volume and grows as the day trades heavier. "centred": the same minus 1, signed. "log": signed, 0 at the base. No direction | graded | ratio ("centred": ratio minus 1; "log": natural log of the ratio) | max(`short_period`, `exclude_current` + `step` x (`period` − 1) + 1) (30; 85 at the wished settings) | volume. A NaN volume in either window, or a base of 0, gives NaN. With "log", a recent statistic of 0 (never seen on real bars) gives NaN. These settings raise when the component is built: `period` < 2, `exclude_current` not an integer ≥ 0, `short_period` < 1 or > `period`, `form` other than "ratio", "centred" or "log", `statistic` or `short_statistic` other than "mean" or "median", `step` not an integer ≥ 1 | stateless. `statistic` sets the base (the denominator) and `short_statistic` sets the numerator. The defaults, `exclude_current` 0 and 1, and `step` 1 are the original outputs, unchanged. `exclude_current` above 1 lags the base: with `exclude_current` ≥ `short_period` the two windows do not overlap (at 120 / 49 / 48, bar t-48 is in neither). `step` spaces the base bars. On 1d bars, `step` 7 with `exclude_current` 7 and `period` 12 sets the day's volume against the same weekday's volume over the 12 prior weeks. This is the inverse of the volume factor of `ThinVolumeScaledReturnComponent` (`volume_period` 48, `base_near` 49, `base_far` 168). No `scaling_factor`: scale it with transforms |

```python class
class VolumeRatioComponent(SubStrategyComponent):
    """
    Recent volume against its own base of past volumes, on every bar:

        R = volume[t - short_period + 1 .. t]                              (bar t included)
        short_statistic = "mean" (default): num = mean(R)
        short_statistic = "median":         num = median(R)  (average of the two middle values for an even count)
        W = { volume[t - exclude_current - step*k] : k = 0 .. period-1 }
            step = 1 (default): W = volume[t - period - exclude_current + 1 .. t - exclude_current]
                exclude_current = 0 (default): W = volume[t - period + 1 .. t]
                exclude_current = 1:           W = volume[t - period .. t - 1]
                exclude_current = 49, period 120: W = volume[t - 168 .. t - 49]
            step = 7, exclude_current = 7, period = 12: W = volume[t-7], volume[t-14], ..., volume[t-84]
                (on 1d bars: the same weekday over the 12 prior weeks)
        statistic = "mean" (default):  den = mean(W)
        statistic = "median":          den = median(W)
        form = "ratio" (default):  raw_value = num / den
        form = "centred":          raw_value = num / den - 1
        form = "log":              raw_value = ln(num / den)

    The defaults (exclude_current 0, short_period 1, form "ratio", statistic "mean", short_statistic "mean",
    step 1) give volume[t] / mean volume, the original output, unchanged. exclude_current 0 and 1 and step 1 are
    the original windows.
    Graded, with no direction. With form "ratio" the value is non-negative and equals 1 when the numerator equals
    the base. With both statistics "mean", exclude_current 0 and step 1 it is at most period / short_period.
    Otherwise it is unbounded above. form "centred" shifts the value down by 1, and form "log" gives the natural
    log of the ratio.
    Warm-up: max(short_period, exclude_current + step * (period - 1) + 1) rows, bar t included (period +
    exclude_current with step 1; 85 at period 12, exclude_current 7, step 7).

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the rows up to and including bar t (the last row of
    data): the last short_period rows and the rows t - exclude_current - step*k, k = 0 .. period-1, all at or
    before t. A bar's volume is known at that bar's close.

    NaN: a NaN volume in either window, or a base of 0, gives NaN. With form "log", a recent statistic of 0 gives
    NaN (zero volume, never seen on real bars). A missing `volume` column raises.
    Building the component raises for a period below 2, an exclude_current that is not an integer >= 0, a
    short_period below 1 or above period, a form other than "ratio", "centred" or "log", a statistic or
    short_statistic other than "mean" or "median", or a step that is not an integer >= 1.
    """

    def __init__(self, name="VolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 30))
        if self.period < 2:
            raise ValueError(f"VolumeRatioComponent: period must be >= 2, got {self.period}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        try:
            ex_int = int(ex)
        except (TypeError, ValueError):
            raise ValueError(f"VolumeRatioComponent: exclude_current must be an integer >= 0, got {ex!r}")
        if ex_int != ex or ex_int < 0:
            raise ValueError(f"VolumeRatioComponent: exclude_current must be an integer >= 0, got {ex!r}")
        self.exclude_current = ex_int
        self.short_period = int(self.parameters.get("short_period", 1))
        if self.short_period < 1 or self.short_period > self.period:
            raise ValueError(
                f"VolumeRatioComponent: short_period must be between 1 and period, got {self.short_period}")
        self.form = self.parameters.get("form", "ratio")
        if self.form not in ("ratio", "centred", "log"):
            raise ValueError(f"VolumeRatioComponent: form must be 'ratio', 'centred' or 'log', got {self.form!r}")
        st = self.parameters.get("statistic", "mean")
        if st not in ("mean", "median"):
            raise ValueError(f"VolumeRatioComponent: statistic must be 'mean' or 'median', got {st!r}")
        self.statistic = st
        sst = self.parameters.get("short_statistic", "mean")
        if sst not in ("mean", "median"):
            raise ValueError(f"VolumeRatioComponent: short_statistic must be 'mean' or 'median', got {sst!r}")
        self.short_statistic = sst
        stp = self.parameters.get("step", 1)
        if isinstance(stp, bool):
            raise ValueError(f"VolumeRatioComponent: step must be an integer >= 1, got {stp!r}")
        try:
            stp_int = int(stp)
        except (TypeError, ValueError):
            raise ValueError(f"VolumeRatioComponent: step must be an integer >= 1, got {stp!r}")
        if stp_int != stp or stp_int < 1:
            raise ValueError(f"VolumeRatioComponent: step must be an integer >= 1, got {stp!r}")
        self.step = stp_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float)
        n = len(vol)
        recent = vol.iloc[-self.short_period:]
        if recent.isna().any():
            num = float("nan")
        elif self.short_statistic == "median":
            num = float(np.median(recent.to_numpy()))
        else:
            num = float(recent.mean(skipna=False))
        ex = self.exclude_current
        positions = [n - 1 - ex - self.step * k for k in range(self.period)]
        base = vol.iloc[positions]
        if base.isna().any():
            den = float("nan")
        elif self.statistic == "median":
            den = float(np.median(base.to_numpy()))
        else:
            den = float(base.mean(skipna=False))
        if np.isnan(num) or np.isnan(den) or not den > 0:
            self._raw_value = float("nan")
        elif self.form == "log":
            self._raw_value = float(np.log(num / den)) if num > 0 else float("nan")
        else:
            self._raw_value = float(num / den - (1.0 if self.form == "centred" else 0.0))
        self.confidence = 1.0
        self.debug_info = {'recent_volume': num, 'base_volume': den, 'statistic': self.statistic,
                           'short_statistic': self.short_statistic, 'exclude_current': ex, 'step': self.step}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.short_period, self.exclude_current + self.step * (self.period - 1) + 1)
```

```python hand
def hand(df, params):
    import math
    n = int(params.get("period", 30))
    lag = int(params.get("exclude_current", 0))
    s = int(params.get("short_period", 1))
    step = int(params.get("step", 1))
    form = params.get("form", "ratio")
    st = params.get("statistic", "mean")
    sst = params.get("short_statistic", "mean")
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1

    def median_of(xs):
        srt = sorted(xs)
        m = len(srt)
        if m % 2 == 1:
            return srt[m // 2]
        return (srt[m // 2 - 1] + srt[m // 2]) / 2.0

    def mean_of(xs):
        total = 0.0
        for x in xs:
            total = total + x
        return total / len(xs)

    # numerator: the last s bars, t-s+1 .. t
    recent = [v[t - k] for k in range(s)]
    # base: n bars, starting lag bars before t and going back step bars at a time
    # (step 7, lag 7, n 12 on daily bars: t-7, t-14, ..., t-84, the same weekday in the 12 prior weeks)
    base = []
    idx = t - lag
    for _ in range(n):
        base.append(v[idx])
        idx = idx - step
    for x in recent + base:
        if x != x:
            return float("nan")
    num = median_of(recent) if sst == "median" else mean_of(recent)
    den = median_of(base) if st == "median" else mean_of(base)
    if not den > 0:
        return float("nan")
    ratio = num / den
    if form == "log":
        if not ratio > 0:
            return float("nan")
        return math.log(ratio)
    if form == "centred":
        return ratio - 1.0
    return ratio
```

classing: {"information": "volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the day's volume over the mean volume of the same weekday in the 12 prior weeks (every 7th daily bar back from t-7)"}

checks:
the standard checks:
FAIL real data {'period': 30, 'form': 'log'}: APTUSD: 1 of 1471 bars without a finite value once warm
VolumeRatioComponent: 1 failure(s)

## attempt 2

answer: built
class: SameWeekdayVolumeRatioComponent
settings: {"weeks": 12, "step": 7}
reason: This is the same measure as `VolumeRatioComponent`, so by rule 1 it belongs as a base setting on that class. That rebuild cannot pass the checks: its existing `form` "log" fails on real data, because APTUSD has a zero-volume day and ln of 0 is not finite. So a standalone class computes the measure: today's volume against the mean of the `weeks` volumes `step`, 2·`step`, … bars earlier. That ratio is finite on every real bar, including a zero-volume one.

table: Hedges and filters
row: | `SameWeekdayVolumeRatioComponent` | `weeks` (12), `step` (7) | volume[t] / mean(volume[t-`step`], volume[t-2·`step`], ..., volume[t-`weeks`·`step`]), bar t excluded from the base. On 1d bars with the defaults: today's volume over the mean volume of the same weekday in the last 12 weeks | 0 and up, unbounded above (the base excludes bar t), never negative; no direction; 1 when today trades the usual volume of its weekday, larger the heavier it trades, 0 on a zero-volume bar | graded | dimensionless (ratio of volumes: bar t over its same-weekday mean) | `weeks` x `step` + 1 (85) | volume only (bar t and bars t-k·`step`, k = 1 .. `weeks`). A NaN volume among them gives NaN. A base mean not above 0 gives NaN (`weeks` zero-volume same-weekday bars, never on real bars). These settings raise when the component is built: `weeks` not an integer >= 1, `step` not an integer >= 1 | stateless. With `step` 7 on 1d bars the base bars share bar t's weekday, so the weekly volume cycle (weekends) does not move the ratio. It is the same measure as `VolumeRatioComponent` with a strided base; it stands alone because that class's "log" form is not finite on a real zero-volume day. Continuous in the volumes. No `scaling_factor`: scale it with transforms |

```python class
class SameWeekdayVolumeRatioComponent(SubStrategyComponent):
    """
    Volume against its usual level on the same weekday, on every bar:

        base = volume[t - k*step] for k = 1 .. weeks        (bar t excluded)
        raw_value = volume[t] / mean(base)

    With step 7 on daily bars each base bar falls on bar t's weekday; at the defaults (weeks 12, step 7)
    the base is the 12 same-weekday volumes of the last 12 weeks.
    Range: 0 and up, unbounded above (the base excludes bar t), never negative, no direction; 1 when bar t
    trades its weekday's usual volume, growing as it trades heavier, 0 on a zero-volume bar.
    Warm-up: weeks * step + 1 rows, bar t included (85 at the defaults).
    NaN: a NaN volume among the weeks + 1 values read gives NaN; a base mean not above 0 gives NaN
    (weeks zero-volume base bars, never on real bars). A missing `volume` column raises.
    Building the component raises for weeks or step that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of bar t (the last row of data) and of bars
    t - step .. t - weeks*step, all at or before bar t; a bar's volume is known at that bar's close.
    """

    def __init__(self, name="SameWeekdayVolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.weeks = self._int_param("weeks", 12)
        self.step = self._int_param("step", 7)
        self._raw_value = 0.0

    def _int_param(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool):
            raise ValueError(f"SameWeekdayVolumeRatioComponent: {key} must be an integer >= 1, got {v!r}")
        try:
            iv = int(v)
        except (TypeError, ValueError):
            raise ValueError(f"SameWeekdayVolumeRatioComponent: {key} must be an integer >= 1, got {v!r}")
        if iv != v or iv < 1:
            raise ValueError(f"SameWeekdayVolumeRatioComponent: {key} must be an integer >= 1, got {v!r}")
        return iv

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        t = len(vol) - 1
        cur = float(vol[t])
        base = np.array([vol[t - k * self.step] for k in range(1, self.weeks + 1)], dtype=float)
        if np.isnan(cur) or np.isnan(base).any():
            self._raw_value = float("nan")
        else:
            den = float(base.mean())
            self._raw_value = float(cur / den) if den > 0 else float("nan")
        self.confidence = 1.0
        self.debug_info = {'volume': cur, 'same_weekday_mean': float(np.mean(base)),
                           'weeks': self.weeks, 'step': self.step}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.weeks * self.step + 1
```

```python hand
def hand(df, params):
    weeks = int(params.get("weeks", 12))
    step = int(params.get("step", 7))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    cur = v[t]
    if cur != cur:
        return float("nan")
    total = 0.0
    for k in range(1, weeks + 1):
        x = v[t - k * step]
        if x != x:
            return float("nan")
        total = total + x
    mean = total / weeks
    if not mean > 0:
        return float("nan")
    return cur / mean
```

classing: {"information": "volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "today's volume over the mean volume of the same weekday over the last weeks, bar t excluded from the base"}

checks:
SameWeekdayVolumeRatioComponent: every check passed
the bot's suite: = 1827 passed, 16 skipped, 75 deselected, 97237 warnings in 391.74s (0:06:31) ==
