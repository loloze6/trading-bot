# VolatilityScaledDistanceFromHighComponent: loop20261203b_r01_run | 076-02.b1_wide-day-low-close-rebound_1d | CloseBelowDayHighPercent

## attempt 1

answer: built
class: DistanceFromHighComponent
settings: {"period": 1, "source": "high", "exclude_current": 0, "form": "percent", "extreme": "high", "base": "close"}
reason: No component gives (high[t] − close[t]) / close[t] x 100. `DistanceFromHighComponent` (`period` 1, `source` "high") measures the same distance of the close from a high, but divides by the high, and it refuses `period` 1. `VolatilityScaledDistanceFromHighComponent` has the close as its base, but it also divides by the return std. So the same class is written again with a `base` setting ("level" by default, "close") and `period` 1 allowed where it is not constant. At the settings above it gives (close[t] − high[t]) / close[t] x 100, and the config's `negate` turns that into the wished measure exactly.
table: Directional components
row: | `DistanceFromHighComponent` | `period` (60), `source` ("close"), `exclude_current` (0), `form` ("percent"), `power` (1.0), `extreme` ("high"), `base` ("level") | R = the highest (`extreme` "high") or lowest (`extreme` "low") value over the last `period` bars with bar t included (`exclude_current` 0), or over bars t-`period` .. t-1 with bar t excluded (`exclude_current` 1). The values come from `source`: "close" reads the close; "high" reads the bar's extreme on the `extreme` side (the `high` column for "high", the `low` column for "low"). P is the base: P = R (`base` "level") or P = close[t] (`base` "close"). `form` "percent": (close[t] − R) / P x 100. `form` "proximity": (1 / (1 + D))^`power`, where D = max(0, (R − close[t]) / P x 100) for "high" and max(0, (close[t] − R) / P x 100) for "low". With `period` 1, `source` "high", `exclude_current` 0 and `base` "close", the output is (close[t] − high[t]) / close[t] x 100 | "high", "percent", `base` "level": `exclude_current` 0 gives 0 to −100, never positive; 1 gives −100 and up, signed. `base` "close": `exclude_current` 0 gives 0 and down, never positive, unbounded below; at the wished settings it is 0 with the close at the day's high and more negative the further the close sits below it (`negate` gives the wished measure, 0 and up). "low", "percent": `exclude_current` 0 gives 0 and up, never negative (below 100 with `base` "close"); 1 is signed. "proximity": above 0, up to 1 (1 at the extreme or beyond it) | graded | percent of the extreme (`base` "level") or of the close (`base` "close"), or a proximity 0 to 1 | `period` + `exclude_current` (60; 1 at the wished settings) | `close`, plus `high` (or `low` with `extreme` "low") when `source` is "high". A NaN in the window, a NaN close[t], an R not above 0, or (with `base` "close") a close[t] not above 0 gives NaN; none of these is ever seen on real bars except a NaN input. These settings raise when the component is built: `period` below 1; `period` 1 with `source` "close" and `exclude_current` 0 (the output would be 0 on every bar); `source` other than "close" or "high"; `exclude_current` not 0 or 1; `form` other than "percent" or "proximity"; `power` not above 0; `extreme` other than "high" or "low"; `base` other than "level" or "close" | stateless. `base` "level" (the default) is the original output, unchanged. `base` "close" counts the distance in percent of the current close. No config step changes a divisor, hence the setting. `period` 1 was refused before; it is allowed now except where it is constant, and every setting that was accepted before gives the same output. At the wished settings on 1d bars it reads the close's depth under the day's high in percent of the close; `negate` gives the wished value. Ignores the open and the volume. No `scaling_factor`: scale it with transforms |

```python class
class DistanceFromHighComponent(SubStrategyComponent):
    """
    Distance of the close from a window's extreme, on every bar:

        window = bars t-period+1 .. t (exclude_current 0) or t-period .. t-1 (exclude_current 1)
        values = close (source "close"), or high (source "high", extreme "high") / low (source "high", extreme "low")
        R = max(values) (extreme "high") or min(values) (extreme "low")
        P = R (base "level", default) or close[t] (base "close")
        form "percent":   (close[t] - R) / P x 100
        form "proximity": (1 / (1 + D)) ** power,
                          D = max(0, (R - close[t]) / P x 100) for "high",
                              max(0, (close[t] - R) / P x 100) for "low"

    With period 1, source "high", exclude_current 0, base "close": (close[t] - high[t]) / close[t] x 100,
    0 with the close at the day's high and more negative as the close sits further below it (negate gives
    the depth under the high in percent of the close).
    Range: "high", "percent", exclude_current 0: never positive (0 to -100 with base "level", unbounded
    below with base "close"); with exclude_current 1 it is signed. "low", "percent", exclude_current 0:
    never negative. "proximity": above 0, up to 1.
    Warm-up: period + exclude_current rows, bar t included.
    NaN: a NaN in the window or a NaN close[t] gives NaN; an R not above 0, or with base "close" a close[t]
    not above 0, gives NaN (never on real bars).
    The defaults (base "level") give the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads close[t] and the close (or high, or low) of the rows t-period-exclude_current+1
    .. t-exclude_current only, all at or before the last row of data (bar t).
    """

    def __init__(self, name="DistanceFromHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters
        self.period = int(p.get("period", 60))
        self.source = p.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"DistanceFromHighComponent: source must be 'close' or 'high', got {self.source!r}")
        ex = p.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(f"DistanceFromHighComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        if self.period < 1:
            raise ValueError(f"DistanceFromHighComponent: period must be >= 1, got {self.period}")
        if self.period == 1 and self.source == "close" and self.exclude_current == 0:
            raise ValueError("DistanceFromHighComponent: period 1 with source 'close' and exclude_current 0 "
                             "is 0 on every bar")
        self.form = p.get("form", "percent")
        if self.form not in ("percent", "proximity"):
            raise ValueError(f"DistanceFromHighComponent: form must be 'percent' or 'proximity', got {self.form!r}")
        self.power = float(p.get("power", 1.0))
        if not self.power > 0:
            raise ValueError(f"DistanceFromHighComponent: power must be above 0, got {self.power}")
        self.extreme = p.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"DistanceFromHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.base = p.get("base", "level")
        if self.base not in ("level", "close"):
            raise ValueError(f"DistanceFromHighComponent: base must be 'level' or 'close', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        stop = n - self.exclude_current
        start = stop - self.period
        if self.source == "close":
            col = "close"
        else:
            col = "high" if self.extreme == "high" else "low"
        win = data[col].astype(float).iloc[start:stop].to_numpy()
        c = float(data["close"].astype(float).iloc[-1])
        if np.isnan(win).any() or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = float(win.max()) if self.extreme == "high" else float(win.min())
        if not r > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.base == "close":
            if not c > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            denom = c
        else:
            denom = r
        if self.form == "percent":
            val = (c - r) / denom * 100.0
        else:
            if self.extreme == "high":
                d = max(0.0, (r - c) / denom * 100.0)
            else:
                d = max(0.0, (c - r) / denom * 100.0)
            val = (1.0 / (1.0 + d)) ** self.power
        self._raw_value = float(val)
        self.confidence = 1.0
        self.debug_info = {"reference": r, "base_price": denom, "close": c}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + self.exclude_current
```

```python hand
def hand(df, params):
    period = int(params.get("period", 60))
    source = params.get("source", "close")
    ex = int(params.get("exclude_current", 0))
    form = params.get("form", "percent")
    power = float(params.get("power", 1.0))
    extreme = params.get("extreme", "high")
    base = params.get("base", "level")
    closes = [float(x) for x in list(df["close"])]
    if source == "close":
        vals = closes
    elif extreme == "high":
        vals = [float(x) for x in list(df["high"])]
    else:
        vals = [float(x) for x in list(df["low"])]
    t = len(closes) - 1
    c = closes[t]
    # window: the period bars ending at t - ex
    window = []
    i = t - ex
    while i > t - ex - period:
        window.append(vals[i])
        i -= 1
    for x in window:
        if x != x:
            return float("nan")
    if c != c:
        return float("nan")
    r = window[0]
    for x in window:
        if extreme == "high" and x > r:
            r = x
        if extreme == "low" and x < r:
            r = x
    if not r > 0:
        return float("nan")
    if base == "close":
        if not c > 0:
            return float("nan")
        p = c
    else:
        p = r
    if form == "percent":
        return (c - r) / p * 100.0
    if extreme == "high":
        d = (r - c) / p * 100.0
    else:
        d = (c - r) / p * 100.0
    if d < 0:
        d = 0.0
    return (1.0 / (1.0 + d)) ** power
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "where the close stands against its window's high (or low) in percent of that extreme or, with base close, of the close; at the wished settings the close against the day's high in percent of the close"}

checks:
the standard checks:
Traceback (most recent call last):
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 275, in <module>
    main()
    ~~~~^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 265, in main
    fails += check_new_setting(old, cls, spec.SETTINGS[-1], old_params(old_text, spec.CLASS))
             ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 210, in check_new_setting
    a, b = values_on(old_cls, base, d), values_on(new_cls, params, d)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 166, in values_on
    c = cls(parameters=dict(params))
  File "old_strategy_components.py", line 1976, in __init__
ValueError: DistanceFromHighComponent: period must be >= 2, got 1

## attempt 2

answer: built
class: VolatilityScaledDistanceFromHighComponent
settings: {"period": 1, "source": "high", "exclude_current": 0, "base": "close", "extreme": "high", "scale": "percent"}
reason: At `period` 1, `source` "high", `exclude_current` 0, `base` "close", this class already reads the close against bar t's own high, divided by close[t], but it also divides by the return std. The new setting `scale` "percent" gives (close[t] − high[t]) / close[t] x 100, and `negate` turns that into the wished (high[t] − close[t]) / close[t] x 100 exactly. `DistanceFromHighComponent` cannot do this: it divides by the high and refuses `period` 1.

table: Directional components
row: | `VolatilityScaledDistanceFromHighComponent` | `period` (20), `vol_period` (20), `source` ("close"), `exclude_current` (1), `base` ("level"), `extreme` ("high"), `scale` ("usual_moves") | (close[t] − R) / D / s with `scale` "usual_moves", (close[t] − R) / D x 100 with `scale` "percent". R = the highest (`extreme` "high") or lowest (`extreme` "low") value of `source` over bars t-`period` .. t-1 (`exclude_current` 1, bar t excluded) or t-`period`+1 .. t (`exclude_current` 0, bar t included). The value is the close with `source` "close". With "high" it is the bar's extreme on the `extreme` side: the `high` column for "high", the `low` column for "low". D = R (`base` "level") or close[t] (`base` "close"). s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t, bar t's included. The output is 0 when s = 0 ("usual_moves"). With `period` 1, `source` "high", `exclude_current` 0, `base` "close", `extreme` "high" and `scale` "percent": (close[t] − high[t]) / close[t] x 100 | unbounded, signed. It is 0 when the close equals R, positive above it, negative below it. "high" with `exclude_current` 0 is never positive on real bars; "low" with `exclude_current` 0 is never negative. At the wished settings it runs from −100 to 0: 0 with the close at the day's high, and linearly more negative as the close sits further below it in percent of the close (`negate` gives the positive reading) | graded | "usual_moves": usual moves. "percent": percent of D | max(`period` + `exclude_current`, `vol_period` + 1) with "usual_moves" (21); `period` + `exclude_current` with "percent" (1 at the wished settings) | Reads the closes (the last `vol_period` + 1 rows with "usual_moves", close[t] and the window with "close"), and the high (or the low with `extreme` "low") over the window rows with `source` "high". A NaN in any value read gives NaN. An R, a return base close, or (with `base` "close") a close[t] not above 0 gives NaN (never on real bars). s = 0 gives 0. These settings raise when the component is built: `period` < 1, `vol_period` < 2, `source` other than "close" or "high", `exclude_current` not 0 or 1, `base` other than "level" or "close", `extreme` other than "high" or "low", `scale` other than "usual_moves" or "percent" | stateless. `scale` "usual_moves" (default) is the original output, unchanged, with all earlier settings. "percent" counts the distance in percent of D instead of in usual one-bar moves; no config step undoes the division by s, hence the setting, and "percent" does not read `vol_period`. On 1d bars the wished settings give how far the close sits under the day's high, in percent of the close. Continuous in the prices. No `scaling_factor`: scale it with transforms |

```python class
class VolatilityScaledDistanceFromHighComponent(SubStrategyComponent):
    """
    Distance of the close from a window extreme, in usual one-bar moves or in percent:

        R = max (extreme "high") or min (extreme "low") of X over
            bars t-period .. t-1     (exclude_current 1, default; bar t excluded)
            bars t-period+1 .. t     (exclude_current 0; bar t included)
        X = close (source "close", default), or the bar's extreme on the `extreme` side
            (source "high": the high column for "high", the low column for "low")
        D = R (base "level", default) or close[t] (base "close")
        s = std (ddof 1) of the vol_period one-bar returns close[j] / close[j-1] - 1, j = t-vol_period+1 .. t
        scale "usual_moves" (default): raw_value = (close[t] - R) / D / s   (0 when s = 0)
        scale "percent":               raw_value = (close[t] - R) / D x 100

    With period 1, source "high", exclude_current 0, base "close", extreme "high", scale "percent":
    (close[t] - high[t]) / close[t] x 100, from -100 to 0. It is 0 with the close at the day's high and grows
    more negative as the close sits further below it. negate gives the positive reading.
    Range: unbounded and signed. It is 0 at R, positive above it and negative below it.
    Warm-up: max(period + exclude_current, vol_period + 1) with "usual_moves"; period + exclude_current with
    "percent". Bar t is included.
    NaN: a NaN in any value read gives NaN. An R, a return base close or (with base "close") a close[t] that is
    not above 0 gives NaN. s = 0 gives 0.
    The defaults (scale "usual_moves") give the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads only the rows up to and including bar t (the last row of data): close, plus
    high or low over at most the last period + exclude_current rows and closes over at most the last
    vol_period + 1 rows.
    """

    def __init__(self, name="VolScaledDistFromHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"VolatilityScaledDistanceFromHighComponent: period must be >= 1, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: vol_period must be >= 2, got {self.vol_period}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: source must be 'close' or 'high', got {self.source!r}")
        ex = self.parameters.get("exclude_current", 1)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.base = self.parameters.get("base", "level")
        if self.base not in ("level", "close"):
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: base must be 'level' or 'close', got {self.base!r}")
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.scale = self.parameters.get("scale", "usual_moves")
        if self.scale not in ("usual_moves", "percent"):
            raise ValueError(
                "VolatilityScaledDistanceFromHighComponent: scale must be 'usual_moves' or 'percent', "
                f"got {self.scale!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        close = data["close"].astype(float)
        if self.exclude_current == 1:
            start, stop = n - 1 - self.period, n - 1
        else:
            start, stop = n - self.period, n
        if self.source == "close":
            col = "close"
        else:
            col = "high" if self.extreme == "high" else "low"
        win = data[col].astype(float).iloc[start:stop]
        c_t = float(close.iloc[-1])
        if win.isna().any() or np.isnan(c_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        R = float(win.max()) if self.extreme == "high" else float(win.min())
        D = R if self.base == "level" else c_t
        if not R > 0 or not D > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.scale == "percent":
            self._raw_value = float((c_t - R) / D * 100.0)
            self.confidence = 1.0
            self.debug_info = {"level": R, "divisor": D, "scale": self.scale}
            return
        cl = close.iloc[-(self.vol_period + 1):].to_numpy()
        if np.isnan(cl).any() or not (cl[:-1] > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = cl[1:] / cl[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        if s == 0:
            self._raw_value = 0.0
        else:
            self._raw_value = float((c_t - R) / D / s)
        self.confidence = 1.0
        self.debug_info = {"level": R, "divisor": D, "std": s, "scale": self.scale}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.scale == "percent":
            return self.period + self.exclude_current
        return max(self.period + self.exclude_current, self.vol_period + 1)
```

```python hand
def hand(df, params):
    import math
    period = int(params.get("period", 20))
    vol_period = int(params.get("vol_period", 20))
    source = params.get("source", "close")
    ex = int(params.get("exclude_current", 1))
    base = params.get("base", "level")
    extreme = params.get("extreme", "high")
    scale = params.get("scale", "usual_moves")
    close = [float(x) for x in list(df["close"])]
    t = len(close) - 1
    if source == "close":
        vals = close
    else:
        vals = [float(x) for x in list(df["high" if extreme == "high" else "low"])]
    # window bars
    if ex == 1:
        idx = list(range(t - period, t))
    else:
        idx = list(range(t - period + 1, t + 1))
    w = [vals[i] for i in idx]
    ct = close[t]
    for x in w + [ct]:
        if x != x:
            return float("nan")
    R = w[0]
    for x in w:
        if extreme == "high" and x > R:
            R = x
        if extreme == "low" and x < R:
            R = x
    D = R if base == "level" else ct
    if not R > 0 or not D > 0:
        return float("nan")
    if scale == "percent":
        return (ct - R) / D * 100.0
    rets = []
    for j in range(t - vol_period + 1, t + 1):
        a, b = close[j - 1], close[j]
        if a != a or b != b or not a > 0:
            return float("nan")
        rets.append(b / a - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for r in rets:
        var += (r - m) ** 2
    s = math.sqrt(var / (len(rets) - 1))
    if s == 0:
        return 0.0
    return (ct - R) / D / s
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "the close's distance from a window extreme (at the wished settings the day's own high), in percent of the close or in usual one-bar moves"}

checks:
VolatilityScaledDistanceFromHighComponent: every check passed
the bot's suite: = 1699 passed, 16 skipped, 75 deselected, 95636 warnings in 138.21s (0:02:18) ==
