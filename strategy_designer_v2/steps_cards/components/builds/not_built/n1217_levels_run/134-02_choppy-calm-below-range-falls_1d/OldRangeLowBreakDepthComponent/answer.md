# not built: n1217_levels_run | 134-02_choppy-calm-below-range-falls_1d | OldRangeLowBreakDepthComponent

## attempt 1

answer: built
class: DistanceFromHighComponent
settings: {"period": 60, "source": "close", "exclude_current": 21, "form": "percent", "extreme": "low"}
reason: The wished measure is the close's percent distance from a past closing low over a window that ends a fixed number of bars before t. This is `DistanceFromHighComponent` (`extreme` "low", `source` "close"), whose `exclude_current` can only shift the window by 0 or 1 bar, so I widened that setting to any integer offset; `clip` with `max` 0, then `negate`, gives max(0, L − close[t]) / L x 100. The offset is 21 so that L = min(close[t-80 .. t-21]), the range the wish states at the idea's settings; its general formula with `gap` 20 would give t-79 .. t-20, one bar later.

table: Directional components
row: | `DistanceFromHighComponent` | `period` (60), `source` ("close"), `exclude_current` (0), `form` ("percent"), `power` (1.0), `extreme` ("high") | R = the highest (`extreme` "high") or lowest (`extreme` "low") value over bars t-`period`-`exclude_current`+1 .. t-`exclude_current`: bar t included with `exclude_current` 0, bars t-`period` .. t-1 with 1, a window ending `exclude_current` bars before t otherwise. The values are those of `source`: "close" reads the close; "high" reads the bar's extreme on the `extreme` side (the `high` column for "high", the `low` column for "low"). `form` "percent": (close[t] - R) / R x 100. `form` "proximity": (1 / (1 + D))^`power`, where D = max(0, (R - close[t]) / R x 100) for "high" and max(0, (close[t] - R) / R x 100) for "low". With `period` 60, `source` "close", `exclude_current` 21, "percent" and "low": (close[t] - min(close[t-80 .. t-21])) / min(close[t-80 .. t-21]) x 100 | "high", "percent": `exclude_current` 0 gives 0 to -100, never positive; 1 or more gives -100 and up, signed. "low", "percent": `exclude_current` 0 gives 0 and up, never negative; 1 or more gives -100 and up, signed, negative and larger in size the further the close sits below the window's low, positive above it. "proximity": above 0, up to 1 (1 at the extreme or beyond it) | graded | percent, or a proximity 0 to 1 | `period` + `exclude_current` (60; 81 at the wished settings) | `close`, plus `high` (or `low` with `extreme` "low") when `source` is "high". A NaN in the window, a NaN close[t], or an R not above 0 gives NaN. These settings raise when the component is built: `period` below 2, `source` other than "close" or "high", `exclude_current` not an integer >= 0, `form` other than "percent" or "proximity", `power` not above 0, `extreme` other than "high" or "low" | stateless. `exclude_current` 0 and 1 are the original outputs, unchanged. A larger `exclude_current` measures the close against the extreme of an older window, which ends `exclude_current` bars before t; the bars between that window and bar t are not read. At the wished settings on 1d bars it gives the close's distance from the lowest close of days t-80 .. t-21; a `clip` with `max` 0, then `negate`, keeps only the depth below that old low. No `scaling_factor`: scale it with transforms |

```python class
class DistanceFromHighComponent(SubStrategyComponent):
    """
    Distance of the close from the extreme of a window that ends exclude_current bars before t:

        W = bars t - period - exclude_current + 1 .. t - exclude_current
            exclude_current = 0 (default): bars t-period+1 .. t (bar t included)
            exclude_current = 1:           bars t-period .. t-1
            exclude_current = 21, period 60: bars t-80 .. t-21
        X = close (source "close"), or the bar's extreme on the extreme side (source "high": the high column
            for extreme "high", the low column for extreme "low")
        R = max(X over W) (extreme "high") or min(X over W) (extreme "low")
        form "percent" (default):  raw_value = (close[t] - R) / R x 100
        form "proximity":          raw_value = (1 / (1 + D)) ** power,
                                   D = max(0, (R - close[t]) / R x 100) ("high"),
                                       max(0, (close[t] - R) / R x 100) ("low")

    Range and sign: "high", "percent" is 0 to -100 with exclude_current 0 and -100 and up, signed, otherwise.
    "low", "percent" is 0 and up with exclude_current 0 and -100 and up, signed, otherwise (negative below the
    window's low, positive above it). "proximity" is above 0, up to 1. Graded and continuous in the prices.
    exclude_current 0 and 1 are the original outputs, unchanged.
    Warm-up: period + exclude_current rows, bar t included.
    NaN: a NaN in the window, a NaN close[t], or an R not above 0 gives NaN.
    Building raises for period < 2, source other than "close"/"high", exclude_current not an integer >= 0,
    form other than "percent"/"proximity", power not above 0, extreme other than "high"/"low".

    WHY THIS CANNOT LEAK: it reads close[t] (the last row) and the close, high or low of bars
    t-period-exclude_current+1 .. t-exclude_current, all at or before bar t.
    """

    def __init__(self, name="DistanceFromHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 60))
        if self.period < 2:
            raise ValueError(f"DistanceFromHighComponent: period must be >= 2, got {self.period}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"DistanceFromHighComponent: source must be 'close' or 'high', got {self.source!r}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        try:
            ex_int = int(ex)
        except (TypeError, ValueError):
            raise ValueError(f"DistanceFromHighComponent: exclude_current must be an integer >= 0, got {ex!r}")
        if ex_int != ex or ex_int < 0:
            raise ValueError(f"DistanceFromHighComponent: exclude_current must be an integer >= 0, got {ex!r}")
        self.exclude_current = ex_int
        self.form = self.parameters.get("form", "percent")
        if self.form not in ("percent", "proximity"):
            raise ValueError(f"DistanceFromHighComponent: form must be 'percent' or 'proximity', got {self.form!r}")
        try:
            self.power = float(self.parameters.get("power", 1.0))
        except (TypeError, ValueError):
            raise ValueError("DistanceFromHighComponent: power must be a number above 0")
        if not self.power > 0:
            raise ValueError(f"DistanceFromHighComponent: power must be above 0, got {self.power}")
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"DistanceFromHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        start = n - self.period - self.exclude_current
        stop = n - self.exclude_current
        if self.source == "close":
            col = "close"
        else:
            col = "high" if self.extreme == "high" else "low"
        window = data[col].astype(float).iloc[start:stop]
        c = float(data["close"].astype(float).iloc[-1])
        if window.isna().any() or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.extreme == "high":
            ref = float(window.max())
        else:
            ref = float(window.min())
        if not ref > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.form == "percent":
            value = (c - ref) / ref * 100.0
        else:
            if self.extreme == "high":
                d = max(0.0, (ref - c) / ref * 100.0)
            else:
                d = max(0.0, (c - ref) / ref * 100.0)
            value = (1.0 / (1.0 + d)) ** self.power
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"reference": ref, "close": c, "exclude_current": self.exclude_current,
                           "extreme": self.extreme}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + self.exclude_current
```

```python hand
def hand(df, params):
    period = int(params.get("period", 60))
    source = params.get("source", "close")
    gap = int(params.get("exclude_current", 0))
    form = params.get("form", "percent")
    power = float(params.get("power", 1.0))
    extreme = params.get("extreme", "high")
    closes = [float(x) for x in list(df["close"])]
    if source == "close":
        xs = closes
    elif extreme == "high":
        xs = [float(x) for x in list(df["high"])]
    else:
        xs = [float(x) for x in list(df["low"])]
    t = len(closes) - 1
    # the window: the period bars ending gap bars before t
    vals = []
    for k in range(period):
        vals.append(xs[t - gap - k])
    c = closes[t]
    for v in vals + [c]:
        if v != v:
            return float("nan")
    ref = vals[0]
    for v in vals:
        if extreme == "high":
            if v > ref:
                ref = v
        else:
            if v < ref:
                ref = v
    if not ref > 0:
        return float("nan")
    if form == "percent":
        return (c - ref) / ref * 100.0
    if extreme == "high":
        d = (ref - c) / ref * 100.0
    else:
        d = (c - ref) / ref * 100.0
    if d < 0:
        d = 0.0
    return (1.0 / (1.0 + d)) ** power
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "percent distance of the close from the lowest close of a 60-bar window that ended 21 bars before t (exclude_current=21, extreme=low): negative below that old range low"}

checks:
the bot's suite fails:
s implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    ts = ts[:gap_point] + [t + pd.Timedelta(hours=gap_hours) for t in ts[gap_point:]]

tests/test_build_core_block_adjusted_significance.py::test_block_adjusted_pvalue_gap_aware_with_a_real_gap
  /home/user/trading-bot/trading-bot/tests/test_build_core_block_adjusted_significance.py:136: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    expected_step = pd.Timedelta(seconds=candle_interval_seconds)

tests/test_build_core_ic_horizons.py: 52 warnings
  /home/user/trading-bot/trading-bot/reporting/run_artifact.py:92: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    span_ok = (ts.shift(-horizon) - ts) == pd.Timedelta(seconds=candle_interval_seconds * horizon)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_built_components.py::test_standard_checks[RankWeightedScaledMoveComponent]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
= 1 failed, 258 passed, 1 skipped, 76 deselected, 1807 warnings in 74.06s (0:01:14) =


## attempt 2

answer: built
class: DistanceFromHighComponent
settings: {"period": 60, "source": "close", "exclude_current": 20, "form": "percent", "extreme": "low"}
reason: `DistanceFromHighComponent` (`extreme` "low", `source` "close") already measures the close against the lowest close of a window, but its window can end at bar t or t-1 only, and the wish needs a base that ends `gap` bars before t. That is a new value of the existing `exclude_current` setting, now any integer >= 0, where k gives the window t-k-`period`+1 .. t-k, which is the wish's formula with `gap` = k. The wished max(0, L − close[t]) / L x 100 is the negative of the "percent" form clipped at 0, which the config gives with `negate` and `clip` (`min` 0). This follows the wish's formula, L = min(close[t-79 .. t-20]); its bracket "t-80 .. t-21" would be `exclude_current` 21.

table: Directional components
row: | `DistanceFromHighComponent` | `period` (60), `source` ("close"), `exclude_current` (0), `form` ("percent"), `power` (1.0), `extreme` ("high") | R = the highest (`extreme` "high") or lowest (`extreme` "low") value over bars t-`exclude_current`-`period`+1 .. t-`exclude_current`: `exclude_current` 0 includes bar t, 1 gives bars t-`period` .. t-1, and k gives the `period` bars ending k bars before t. The values are those of `source`: "close" reads the close; "high" reads the bar's extreme on the `extreme` side (the `high` column for "high", the `low` column for "low"). `form` "percent": (close[t] − R) / R x 100. `form` "proximity": (1 / (1 + D))^`power`, where D = max(0, (R − close[t]) / R x 100) for "high" and max(0, (close[t] − R) / R x 100) for "low". With `period` 60, `source` "close", `exclude_current` 20, `extreme` "low": (close[t] − min(close[t-79 .. t-20])) / min(close[t-79 .. t-20]) x 100 | "high", "percent": `exclude_current` 0 gives 0 to −100, never positive; above 0 gives −100 and up, signed. "low", "percent": `exclude_current` 0 gives 0 and up, never negative; above 0 gives −100 and up, signed, negative and larger in size the further the close sits below the window's low, positive above it. "proximity": above 0, up to 1 (1 at the extreme or beyond it) | graded | percent, or a proximity 0 to 1 | `period` + `exclude_current` (60; 80 at the wished settings) | `close`, plus `high` (or `low` with `extreme` "low") when `source` is "high". A NaN in the window, a NaN close[t], or an R not above 0 gives NaN. These settings raise when the component is built: `period` below 2, `source` other than "close" or "high", `exclude_current` not an integer >= 0, `form` other than "percent" or "proximity", `power` not above 0, `extreme` other than "high" or "low" | stateless. `exclude_current` 0 and 1 and every earlier setting give the original outputs, unchanged. `exclude_current` above 1 sets the window back by that many bars, so the level is an old range's extreme that recent bars cannot move. With `exclude_current` 20, `period` 60, "close" and "low", `negate` then `clip` with `min` 0 gives max(0, L − close[t]) / L x 100, the depth below the old 60-bar closing low that ended 20 bars ago. No `scaling_factor`: scale it with transforms |

```python class
class DistanceFromHighComponent(SubStrategyComponent):
    """
    Distance of the close from the extreme of a window of bars:

        W = bars t - exclude_current - period + 1 .. t - exclude_current
            exclude_current 0 (default): bars t-period+1 .. t (bar t included)
            exclude_current 1:           bars t-period .. t-1
            exclude_current k:           the period bars ending k bars before t
        X = close (source "close"); with source "high", the high column (extreme "high") or the low column
            (extreme "low")
        R = max(X over W) (extreme "high") or min(X over W) (extreme "low")
        form "percent" (default): raw_value = (close[t] - R) / R x 100
        form "proximity": raw_value = (1 / (1 + D)) ** power,
            D = max(0, (R - close[t]) / R x 100) for "high", max(0, (close[t] - R) / R x 100) for "low"

    Range: "high", "percent": 0 to -100 with exclude_current 0, -100 and up (signed) above 0. "low", "percent":
    0 and up with exclude_current 0, -100 and up (signed) above 0. "proximity": above 0, up to 1.
    Graded and continuous in the prices. exclude_current 0 and 1 are the original outputs, unchanged.
    Warm-up: period + exclude_current rows, bar t included.

    WHY THIS CANNOT LEAK: it reads close[t] (the last row) and the source column over the window rows
    t - exclude_current - period + 1 .. t - exclude_current, all at or before bar t.

    NaN: a NaN in the window, a NaN close[t], or an R not above 0 gives NaN.
    Building the component raises for a period below 2, a source other than "close" or "high", an exclude_current
    that is not an integer >= 0, a form other than "percent" or "proximity", a power not above 0, or an extreme
    other than "high" or "low".
    """

    def __init__(self, name="DistanceFromHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 60))
        if self.period < 2:
            raise ValueError(f"DistanceFromHighComponent: period must be >= 2, got {self.period}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"DistanceFromHighComponent: source must be 'close' or 'high', got {self.source!r}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        try:
            ex_int = int(ex)
        except (TypeError, ValueError):
            raise ValueError(f"DistanceFromHighComponent: exclude_current must be an integer >= 0, got {ex!r}")
        if ex_int != ex or ex_int < 0:
            raise ValueError(f"DistanceFromHighComponent: exclude_current must be an integer >= 0, got {ex!r}")
        self.exclude_current = ex_int
        self.form = self.parameters.get("form", "percent")
        if self.form not in ("percent", "proximity"):
            raise ValueError(f"DistanceFromHighComponent: form must be 'percent' or 'proximity', got {self.form!r}")
        try:
            self.power = float(self.parameters.get("power", 1.0))
        except (TypeError, ValueError):
            raise ValueError("DistanceFromHighComponent: power must be a number above 0")
        if not self.power > 0:
            raise ValueError(f"DistanceFromHighComponent: power must be above 0, got {self.power}")
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"DistanceFromHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if self.source == "close":
            col = "close"
        else:
            col = "high" if self.extreme == "high" else "low"
        n = len(data)
        stop = n - self.exclude_current
        start = stop - self.period
        win = data[col].astype(float).iloc[start:stop].to_numpy()
        c = float(data["close"].astype(float).iloc[-1])
        if np.isnan(win).any() or np.isnan(c):
            self._raw_value = float("nan")
        else:
            ref = float(win.max()) if self.extreme == "high" else float(win.min())
            if not ref > 0:
                self._raw_value = float("nan")
            elif self.form == "percent":
                self._raw_value = float((c - ref) / ref * 100.0)
            else:
                if self.extreme == "high":
                    d = max(0.0, (ref - c) / ref * 100.0)
                else:
                    d = max(0.0, (c - ref) / ref * 100.0)
                self._raw_value = float((1.0 / (1.0 + d)) ** self.power)
            self.debug_info = {'reference': ref, 'close': c, 'exclude_current': self.exclude_current}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + self.exclude_current
```

```python hand
def hand(df, params):
    p = int(params.get("period", 60))
    src = params.get("source", "close")
    k = int(params.get("exclude_current", 0))
    form = params.get("form", "percent")
    pw = float(params.get("power", 1.0))
    ext = params.get("extreme", "high")
    closes = [float(x) for x in list(df["close"])]
    if src == "close":
        vals = closes
    else:
        vals = [float(x) for x in list(df["high" if ext == "high" else "low"])]
    t = len(closes) - 1
    window = []
    i = t - k - p + 1
    while i <= t - k:
        window.append(vals[i])
        i += 1
    c = closes[t]
    for v in window + [c]:
        if v != v:
            return float("nan")
    ref = window[0]
    for v in window:
        if ext == "high" and v > ref:
            ref = v
        if ext == "low" and v < ref:
            ref = v
    if not ref > 0:
        return float("nan")
    if form == "percent":
        return (c - ref) / ref * 100.0
    if ext == "high":
        d = (ref - c) / ref * 100.0
    else:
        d = (c - ref) / ref * 100.0
    if d < 0:
        d = 0.0
    return (1.0 / (1.0 + d)) ** pw
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "percent distance of the close from the lowest close of the 60 bars ending 20 bars ago (an old range's floor), grows with a rise"}

checks:
the bot's suite fails:
s implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    ts = ts[:gap_point] + [t + pd.Timedelta(hours=gap_hours) for t in ts[gap_point:]]

tests/test_build_core_block_adjusted_significance.py::test_block_adjusted_pvalue_gap_aware_with_a_real_gap
  /home/user/trading-bot/trading-bot/tests/test_build_core_block_adjusted_significance.py:136: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    expected_step = pd.Timedelta(seconds=candle_interval_seconds)

tests/test_build_core_ic_horizons.py: 52 warnings
  /home/user/trading-bot/trading-bot/reporting/run_artifact.py:92: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    span_ok = (ts.shift(-horizon) - ts) == pd.Timedelta(seconds=candle_interval_seconds * horizon)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_built_components.py::test_standard_checks[RankWeightedScaledMoveComponent]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
= 1 failed, 258 passed, 1 skipped, 76 deselected, 1807 warnings in 70.97s (0:01:10) =


## attempt 3

answer: built
class: DistanceFromHighComponent
settings: {"period": 60, "source": "close", "exclude_current": 21, "form": "percent", "extreme": "low"}
reason: `DistanceFromHighComponent` with `extreme` "low", `source` "close" and `form` "percent" already computes (close[t] − L) / L × 100. The config's `negate` then `clip` with `min` 0 give the wished max(0, L − close[t]) / L × 100. The only missing piece is a window that ends more than 1 bar before t. That is a new value of the existing `exclude_current` setting (any integer ≥ 0, not a second setting), and its values 0 and 1 keep today's output. `exclude_current` 21 gives the idea's window close[t-80 .. t-21]; the wish's general formula with `gap` g is `exclude_current` g.

table: Directional components
row: | `DistanceFromHighComponent` | `period` (60), `source` ("close"), `exclude_current` (0), `form` ("percent"), `power` (1.0), `extreme` ("high") | R = the highest (`extreme` "high") or lowest (`extreme` "low") value over bars t-`exclude_current`-`period`+1 .. t-`exclude_current` (`exclude_current` 0: the last `period` bars, bar t included; 1: bars t-`period` .. t-1; 21 with `period` 60: bars t-80 .. t-21). The values are those of `source`: "close" reads the close; "high" reads the bar's extreme on the `extreme` side (the `high` column for "high", the `low` column for "low"). `form` "percent": (close[t] − R) / R × 100. `form` "proximity": (1 / (1 + D))^`power`, where D = max(0, (R − close[t]) / R × 100) for "high" and max(0, (close[t] − R) / R × 100) for "low". With `period` 60, `source` "close", `exclude_current` 21, `extreme` "low": (close[t] − min(close[t-80..t-21])) / min(close[t-80..t-21]) × 100 | "high", "percent": `exclude_current` 0 gives 0 to −100, never positive; above 0 gives −100 and up, signed. "low", "percent": `exclude_current` 0 gives 0 and up, never negative; above 0 gives −100 and up, signed: negative and larger in size the further the close sits below the earlier low, positive above it. "proximity": above 0, up to 1 (1 at the extreme or beyond it) | graded | percent, or a proximity 0 to 1 | `period` + `exclude_current` (60; 81 at the wished settings) | `close`, plus `high` (or `low` with `extreme` "low") when `source` is "high". A NaN in the window, a NaN close[t], or an R not above 0 gives NaN. These settings raise when the component is built: `period` below 2, `source` other than "close" or "high", `exclude_current` not an integer >= 0, `form` other than "percent" or "proximity", `power` not above 0, `extreme` other than "high" or "low" | stateless. `extreme` "high" (default) is the original output, unchanged, and `exclude_current` 0 and 1 are the original windows, unchanged. An `exclude_current` above 1 ends the window that many bars before t, so the level is an older range's extreme that the last `exclude_current` bars cannot move. With `extreme` "low", "percent" and `exclude_current` 21, `negate` then `clip` `min` 0 give the depth of the close under the 60-day closing low that ended 21 days ago. No `scaling_factor`: scale it with transforms |

```python class
class DistanceFromHighComponent(SubStrategyComponent):
    """
    Distance of the close from a window's extreme, on every bar:

        W = bars t - exclude_current - period + 1 .. t - exclude_current
            exclude_current = 0 (default): the last `period` bars, bar t included
            exclude_current = 1:           bars t - period .. t - 1
            exclude_current = 21, period 60: bars t - 80 .. t - 21
        X = close (source "close"), or the bar's extreme on the `extreme` side (source "high":
            the `high` column for extreme "high", the `low` column for extreme "low")
        R = max(X over W) (extreme "high") or min(X over W) (extreme "low")
        form "percent" (default): raw_value = (close[t] - R) / R x 100
        form "proximity":         raw_value = (1 / (1 + D)) ** power,
            D = max(0, (R - close[t]) / R x 100) for "high", max(0, (close[t] - R) / R x 100) for "low"

    Range and sign: "high", "percent": 0 to -100 with exclude_current 0, -100 and up (signed) otherwise.
    "low", "percent": 0 and up with exclude_current 0, -100 and up (signed) otherwise: negative below the
    earlier low, positive above it. "proximity": above 0, up to 1. Graded; with "percent" it grows with a rise.
    Defaults (extreme "high", exclude_current 0) and exclude_current 1 are the original outputs, unchanged.
    Warm-up: period + exclude_current rows, bar t included.
    NaN: a NaN in the window, a NaN close[t], or an R not above 0 gives NaN.
    Building the component raises for a period below 2, a source other than "close" or "high", an
    exclude_current that is not an integer >= 0, a form other than "percent" or "proximity", a power not
    above 0, or an extreme other than "high" or "low".

    WHY THIS CANNOT LEAK: it reads close[t] (the last row of data) and the `source` column over bars
    t - exclude_current - period + 1 .. t - exclude_current, all at or before bar t.
    """

    def __init__(self, name="DistanceFromHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 60))
        if self.period < 2:
            raise ValueError(f"DistanceFromHighComponent: period must be >= 2, got {self.period}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"DistanceFromHighComponent: source must be 'close' or 'high', got {self.source!r}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        try:
            ex_int = int(ex)
        except (TypeError, ValueError):
            raise ValueError(f"DistanceFromHighComponent: exclude_current must be an integer >= 0, got {ex!r}")
        if ex_int != ex or ex_int < 0:
            raise ValueError(f"DistanceFromHighComponent: exclude_current must be an integer >= 0, got {ex!r}")
        self.exclude_current = ex_int
        self.form = self.parameters.get("form", "percent")
        if self.form not in ("percent", "proximity"):
            raise ValueError(f"DistanceFromHighComponent: form must be 'percent' or 'proximity', got {self.form!r}")
        try:
            self.power = float(self.parameters.get("power", 1.0))
        except (TypeError, ValueError):
            raise ValueError("DistanceFromHighComponent: power must be a number above 0")
        if not (np.isfinite(self.power) and self.power > 0):
            raise ValueError(f"DistanceFromHighComponent: power must be above 0, got {self.power}")
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"DistanceFromHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float)
        if self.source == "close":
            col = 'close'
        else:
            col = 'high' if self.extreme == "high" else 'low'
        x = data[col].astype(float)
        n = len(x)
        stop = n - self.exclude_current
        start = stop - self.period
        window = x.iloc[start:stop]
        c = float(close.iloc[-1])
        if window.isna().any() or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = float(window.max()) if self.extreme == "high" else float(window.min())
        if not r > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.form == "percent":
            value = (c - r) / r * 100.0
        else:
            if self.extreme == "high":
                d = max(0.0, (r - c) / r * 100.0)
            else:
                d = max(0.0, (c - r) / r * 100.0)
            value = (1.0 / (1.0 + d)) ** self.power
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'reference': r, 'close': c, 'exclude_current': self.exclude_current}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.exclude_current
```

```python hand
def hand(df, params):
    period = int(params.get("period", 60))
    source = params.get("source", "close")
    gap = int(params.get("exclude_current", 0))
    form = params.get("form", "percent")
    power = float(params.get("power", 1.0))
    extreme = params.get("extreme", "high")
    closes = [float(v) for v in list(df["close"])]
    if source == "close":
        xs = closes
    elif extreme == "high":
        xs = [float(v) for v in list(df["high"])]
    else:
        xs = [float(v) for v in list(df["low"])]
    t = len(closes) - 1
    c = closes[t]
    # the window: the `period` bars ending `gap` bars before t
    vals = []
    for k in range(period):
        vals.append(xs[t - gap - k])
    for v in vals:
        if v != v:
            return float("nan")
    if c != c:
        return float("nan")
    ref = vals[0]
    for v in vals:
        if extreme == "high":
            if v > ref:
                ref = v
        else:
            if v < ref:
                ref = v
    if not ref > 0:
        return float("nan")
    if form == "percent":
        return (c - ref) / ref * 100.0
    if extreme == "high":
        d = (ref - c) / ref * 100.0
    else:
        d = (c - ref) / ref * 100.0
    if d < 0:
        d = 0.0
    return (1.0 / (1.0 + d)) ** power
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "breakout", "method": "one rule", "why": "percent distance of the close from the lowest close of a 60-bar range that ended 21 bars ago; negated and clipped at 0 it is the depth of a break below that old range's low"}

checks:
the bot's suite fails:
s implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    ts = ts[:gap_point] + [t + pd.Timedelta(hours=gap_hours) for t in ts[gap_point:]]

tests/test_build_core_block_adjusted_significance.py::test_block_adjusted_pvalue_gap_aware_with_a_real_gap
  /home/user/trading-bot/trading-bot/tests/test_build_core_block_adjusted_significance.py:136: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    expected_step = pd.Timedelta(seconds=candle_interval_seconds)

tests/test_build_core_ic_horizons.py: 52 warnings
  /home/user/trading-bot/trading-bot/reporting/run_artifact.py:92: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    span_ok = (ts.shift(-horizon) - ts) == pd.Timedelta(seconds=candle_interval_seconds * horizon)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_built_components.py::test_standard_checks[RankWeightedScaledMoveComponent]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
= 1 failed, 258 passed, 1 skipped, 76 deselected, 1807 warnings in 71.49s (0:01:11) =

