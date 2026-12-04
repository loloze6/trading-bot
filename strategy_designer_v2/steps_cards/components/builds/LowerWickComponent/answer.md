# LowerWickComponent: loop20261203b_r02_run | 102-01_long-lower-shadow-rise_1d | LowerWickMeanRange

## attempt 1

answer: built
class: LowerWickComponent
settings: {"relative_to": "mean_range", "base_period": 20}
reason: `LowerWickComponent` measures the lower shadow, but only against the bar's own range or its close. Dividing it by the mean bar range of the last 20 bars is a new value of `relative_to`, and it needs a `base_period` window, as `UpperWickComponent` has. The defaults keep "range" and "close" exactly as they were.

table: Hedges and filters
row: | `LowerWickComponent` | `relative_to` ("range"), `base_period` (30) | W = min(open[t], close[t]) − low[t]. "range": W / (high[t] − low[t]), 0.0 when high[t] = low[t]. "close": W / close[t] x 100. "mean_range": W / B, B = mean(high[i] − low[i]) over i = t-`base_period`+1 .. t, bar t included, 0.0 when B = 0. With "mean_range" and `base_period` 20: (min(open[t], close[t]) − low[t]) / mean(high[i] − low[i], i = t-19 .. t) | "range": 0 to 1. "close": 0 and up. "mean_range": 0 and up, at most `base_period` (the mean includes bar t's range). Never negative on real bars; no direction. 0 when the bar has no lower shadow, growing linearly as the shadow lengthens | graded | "range": share of the bar's range. "close": percent of the close. "mean_range": mean bar ranges | 1 with "range" or "close"; `base_period` with "mean_range" (20 at the wished settings) | open, high, low, close of bar t; with "mean_range" also high and low of the last `base_period` rows. A NaN in any value read gives NaN. B = 0 with "mean_range" (never on real bars) reads 0.0. These settings raise when the component is built: `relative_to` other than "range", "close" or "mean_range", `base_period` < 1 | stateless. "range" and "close" are the original outputs, unchanged, and `base_period` is read only by "mean_range". This is the counterpart of `UpperWickComponent` "mean_range", which measures the shadow above the body. Continuous in the prices. On 1d bars the wished settings give the day's lower shadow in 20-day mean daily ranges. No `scaling_factor`: scale it with transforms |

```python class
class LowerWickComponent(SubStrategyComponent):
    """
    The lower shadow of bar t, against its range, its price, or the mean bar range:

        W = min(open[t], close[t]) - low[t]
        relative_to = "range" (default): raw_value = W / (high[t] - low[t]), 0.0 when high[t] = low[t]
        relative_to = "close":           raw_value = W / close[t] x 100
        relative_to = "mean_range":      raw_value = W / B, B = mean(high[i] - low[i]) over
                                         i = t-base_period+1 .. t (bar t included), 0.0 when B = 0

    With "mean_range" and base_period 20 the output is
    (min(open[t], close[t]) - low[t]) / mean(high[i] - low[i], i = t-19 .. t).

    Range and sign: "range" runs from 0 to 1. "close" is 0 and up. "mean_range" is 0 and up, at most base_period
    (the mean includes bar t's range). The value is never negative on real bars and has no direction. It is 0 with
    no lower shadow and grows linearly as the shadow lengthens.
    "range" and "close" are the original outputs, unchanged; base_period is read only by "mean_range".
    Warm-up: 1 row with "range" or "close"; base_period rows with "mean_range".

    NaN: a NaN in any value read gives NaN. B = 0 (never on real bars) gives 0.0. A missing column raises.
    Building the component raises for a relative_to other than "range", "close" or "mean_range", or a
    base_period below 1.

    WHY THIS CANNOT LEAK: it reads the open, high, low and close of bar t (the last row of data), and with
    "mean_range" the high and low of the last base_period rows ending at bar t; every value is known at bar t's close.
    """

    def __init__(self, name="LowerWick", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.relative_to = self.parameters.get("relative_to", "range")
        if self.relative_to not in ("range", "close", "mean_range"):
            raise ValueError(
                f"LowerWickComponent: relative_to must be 'range', 'close' or 'mean_range', got {self.relative_to!r}")
        self.base_period = int(self.parameters.get("base_period", 30))
        if self.base_period < 1:
            raise ValueError(f"LowerWickComponent: base_period must be >= 1, got {self.base_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data['open'].iloc[-1])
        h = float(data['high'].iloc[-1])
        l = float(data['low'].iloc[-1])
        c = float(data['close'].iloc[-1])
        if np.isnan(o) or np.isnan(h) or np.isnan(l) or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = min(o, c) - l
        if self.relative_to == "range":
            rng = h - l
            value = w / rng if rng != 0 else 0.0
            base = rng
        elif self.relative_to == "close":
            value = w / c * 100.0 if c != 0 else float("nan")
            base = c
        else:
            n = self.base_period
            hi = data['high'].astype(float).iloc[-n:]
            lo = data['low'].astype(float).iloc[-n:]
            if hi.isna().any() or lo.isna().any():
                value = float("nan")
                base = float("nan")
            else:
                base = float((hi - lo).mean())
                value = w / base if base != 0 else 0.0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'wick': w, 'base': base, 'relative_to': self.relative_to}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.base_period if self.relative_to == "mean_range" else 1
```

```python hand
def hand(df, params):
    rel = params.get("relative_to", "range")
    n = int(params.get("base_period", 30))
    o = [float(x) for x in list(df["open"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    for x in (o[t], h[t], l[t], c[t]):
        if x != x:
            return float("nan")
    body_bottom = o[t] if o[t] < c[t] else c[t]
    wick = body_bottom - l[t]
    if rel == "range":
        r = h[t] - l[t]
        if r == 0:
            return 0.0
        return wick / r
    if rel == "close":
        return wick / c[t] * 100.0
    # mean_range: mean of high - low over bars t-n+1 .. t
    total = 0.0
    for k in range(n):
        i = t - k
        if h[i] != h[i] or l[i] != l[i]:
            return float("nan")
        total = total + (h[i] - l[i])
    b = total / n
    if b == 0:
        return 0.0
    return wick / b
```

classing: {"information": "price", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the bar's lower shadow (body bottom minus low) in mean bar ranges over the last base_period bars, bar t included"}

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
  File "old_strategy_components.py", line 2497, in __init__
ValueError: LowerWickComponent: relative_to must be 'range' or 'close', got 'mean_range'

## attempt 2

answer: built
class: LowerWickComponent
settings: {"relative_to": "range", "base_period": 20}
reason: `LowerWickComponent` measures the lower shadow but divides it only by bar t's own range or its close. The wish divides by the mean bar range over 20 bars, so the range base gets a window length, `base_period`. Its default of 1 is bar t's own range, the original output, unchanged. A new value of `relative_to` cannot be checked against the old class (which raises on it), so the window is a new setting on the existing "range" base rather than a second way to choose the base.

table: Hedges and filters
row: | `LowerWickComponent` | `relative_to` ("range"), `base_period` (1) | W = min(open[t], close[t]) − low[t]. "range": W / B, B = mean(high[i] − low[i]) over i = t-`base_period`+1 .. t, bar t included (`base_period` 1: bar t's own range), 0.0 when B = 0. "close": W / close[t] x 100. With "range" and `base_period` 20: (min(open[t], close[t]) − low[t]) / mean(high[i] − low[i], i = t-19 .. t) | "range": 0 to `base_period` (0 to 1 at the default, since the mean includes bar t's range), never negative on real bars; no direction; 0 with no lower shadow, growing linearly as the shadow lengthens against the mean range. "close": 0 and up | graded | "range": share of the bar's range (`base_period` 1) or mean bar ranges. "close": percent of the close | `base_period` with "range" (1 at the default; 20 at the wished settings); 1 with "close" | open, low, close of bar t; high of bar t and, with "range", high and low of the last `base_period` rows. A NaN in any value read gives NaN. With "close", a close[t] not above 0 gives NaN (never on real bars). B = 0 reads 0.0. These settings raise when the component is built: `relative_to` other than "range" or "close", `base_period` < 1, `base_period` other than 1 with "close" | stateless. `base_period` 1 (default) is the original output, unchanged. A `base_period` above 1 counts the shadow in mean bar ranges, the lower-shadow counterpart of `UpperWickComponent` "mean_range" (`exclude_current` 0). Continuous in the prices. On 1d bars the wished settings give the day's lower shadow in 20-day mean daily ranges. No `scaling_factor`: scale it with transforms |

```python class
class LowerWickComponent(SubStrategyComponent):
    """
    The lower shadow of bar t against a base, on every bar:

        W = min(open[t], close[t]) - low[t]
        relative_to = "range" (default): raw_value = W / B,
            B = mean(high[i] - low[i]) over i = t - base_period + 1 .. t  (bar t included)
            base_period = 1 (default): B = high[t] - low[t], the original output, unchanged
            raw_value = 0.0 when B = 0
        relative_to = "close": raw_value = W / close[t] x 100

    With relative_to "range" and base_period 20 the output is
    (min(open[t], close[t]) - low[t]) / mean(high[i] - low[i], i = t-19 .. t).
    Range: "range" is 0 to base_period on real bars (the mean includes bar t's range, which is at least W),
    0 to 1 at the default; "close" is 0 and up. Never negative on real bars, no direction: 0 with no lower
    shadow, growing linearly as the shadow lengthens.
    Warm-up: base_period rows with "range" (1 at the default), 1 row with "close".

    WHY THIS CANNOT LEAK: it reads the open, low and close of bar t (the last row of data) and the high and low
    of the last base_period rows, bar t included; nothing after bar t.

    NaN: a NaN in any value read gives NaN. With "close", a close[t] not above 0 gives NaN (never on real bars).
    B = 0 reads 0.0. A missing column raises.
    Building the component raises for a relative_to other than "range" or "close", a base_period below 1, or a
    base_period other than 1 with "close".
    """

    def __init__(self, name="LowerWick", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.relative_to = self.parameters.get("relative_to", "range")
        if self.relative_to not in ("range", "close"):
            raise ValueError(
                f"LowerWickComponent: relative_to must be 'range' or 'close', got {self.relative_to!r}")
        bp = self.parameters.get("base_period", 1)
        try:
            bp_int = int(bp)
        except (TypeError, ValueError):
            raise ValueError(f"LowerWickComponent: base_period must be an integer >= 1, got {bp!r}")
        if bp_int != bp or bp_int < 1:
            raise ValueError(f"LowerWickComponent: base_period must be an integer >= 1, got {bp!r}")
        if self.relative_to == "close" and bp_int != 1:
            raise ValueError("LowerWickComponent: base_period is read only with relative_to 'range'")
        self.base_period = bp_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data['open'].iloc[-1])
        h = float(data['high'].iloc[-1])
        l = float(data['low'].iloc[-1])
        c = float(data['close'].iloc[-1])
        if np.isnan(o) or np.isnan(h) or np.isnan(l) or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = min(o, c) - l
        if self.relative_to == "close":
            if not c > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float(w / c * 100.0)
            base = c
        else:
            n = self.base_period
            hs = data['high'].iloc[-n:].astype(float).to_numpy()
            ls = data['low'].iloc[-n:].astype(float).to_numpy()
            if np.isnan(hs).any() or np.isnan(ls).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            base = float(np.mean(hs - ls))
            self._raw_value = float(w / base) if base != 0 else 0.0
        self.confidence = 1.0
        self.debug_info = {'lower_wick': w, 'base': base, 'relative_to': self.relative_to,
                           'base_period': self.base_period}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.base_period if self.relative_to == "range" else 1
```

```python hand
def hand(df, params):
    rel = params.get("relative_to", "range")
    n = int(params.get("base_period", 1))
    o = [float(x) for x in list(df["open"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    for x in (o[t], h[t], l[t], c[t]):
        if x != x:
            return float("nan")
    body_bottom = o[t] if o[t] < c[t] else c[t]
    wick = body_bottom - l[t]
    if rel == "close":
        if not c[t] > 0:
            return float("nan")
        return wick / c[t] * 100.0
    total = 0.0
    for k in range(n):
        hi = h[t - k]
        lo = l[t - k]
        if hi != hi or lo != lo:
            return float("nan")
        total = total + (hi - lo)
    mean_range = total / n
    if mean_range == 0:
        return 0.0
    return wick / mean_range
```

classing: {"information": "price", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the bar's lower shadow (min of open and close minus the low) in mean bar ranges over base_period bars, bar t included"}

checks:
LowerWickComponent: every check passed
the bot's suite: = 1699 passed, 16 skipped, 75 deselected, 95636 warnings in 162.91s (0:02:42) ==

---

# The same setting (base_period) built by loop20261203b_r01_run, with exclude_current (kept by the merge; the class kept is this one, r01's, which reads both runs' settings: runs/NIGHT_MERGE_R01_LOWERWICK_RUN.md)

# LowerWickComponent: loop20261203b_r01_run | 102-01_lower-shadow-length-rebound_1d | LowerWickComponent mean_range

## attempt 1

answer: built
class: LowerWickComponent
settings: {"relative_to": "mean_range", "base_period": 20, "exclude_current": 0}
reason: `LowerWickComponent` measures the lower shadow only against the bar's own range or its close. Measuring it in mean bar ranges over a window is a new way of doing what `relative_to` already does, so it is a new value of that setting. Its window and its `exclude_current` option are new settings, read only by that value, as in `UpperWickComponent` "mean_range". The defaults keep today's output exactly.

table: Hedges and filters
row: | `LowerWickComponent` | `relative_to` ("range"), `base_period` (30), `exclude_current` (0) | W = min(open[t], close[t]) − low[t]. "range": W / (high[t] − low[t]), 0.0 when high[t] = low[t]. "close": W / close[t] x 100. "mean_range": W / B, B = mean(high[i] − low[i]) over i = t-`exclude_current`-`base_period`+1 .. t-`exclude_current` (`exclude_current` 0: bar t included; 1: bars t-`base_period` .. t-1), 0.0 when B = 0. With "mean_range", `base_period` 20, `exclude_current` 0: (min(open[t], close[t]) − low[t]) / mean(high[i] − low[i], i = t-19 .. t) | "range": 0 to 1. "close": 0 and up. "mean_range": 0 and up, at most `base_period` with `exclude_current` 0 (the mean includes bar t's range), unbounded above with 1. Never negative on real bars; no direction; 0 when the bar has no lower shadow, growing linearly as the shadow lengthens | graded | "range": share of the bar's range. "close": percent of the close. "mean_range": mean bar ranges | 1 with "range" or "close"; `base_period` + `exclude_current` with "mean_range" (20 at the wished settings) | open, high, low, close of bar t; with "mean_range" also high and low of the base rows. A NaN in any value read gives NaN. With "close", a close[t] not above 0 gives NaN (never on real bars). A zero range ("range") or B = 0 ("mean_range", never on real bars) reads 0.0. These settings raise when the component is built: `relative_to` other than "range", "close" or "mean_range", `base_period` < 1, `exclude_current` not 0 or 1 | stateless. `relative_to` "range" and "close" are the original outputs, unchanged; `base_period` and `exclude_current` are read only by "mean_range". This is the shadow below the body, the counterpart of `UpperWickComponent`. With `exclude_current` 1, bar t's own range cannot raise its base. Continuous in the prices. On 1d bars the wished settings give the day's lower shadow in 20-day mean daily ranges. No `scaling_factor`: scale it with transforms |

```python class
class LowerWickComponent(SubStrategyComponent):
    """
    The lower shadow of bar t, against a base:

        W = min(open[t], close[t]) - low[t]
        relative_to = "range" (default): raw_value = W / (high[t] - low[t]), 0.0 when high[t] = low[t]
        relative_to = "close":           raw_value = W / close[t] x 100
        relative_to = "mean_range":      raw_value = W / B,
            B = mean(high[i] - low[i]) over i = t-exclude_current-base_period+1 .. t-exclude_current
            (exclude_current 0: bar t included; 1: bars t-base_period .. t-1), 0.0 when B = 0

    "range" and "close" are the original outputs, unchanged; base_period (30) and exclude_current (0) are read
    only by "mean_range".
    Range: "range" 0 to 1; "close" 0 and up; "mean_range" 0 and up, at most base_period with exclude_current 0,
    unbounded above with 1. Never negative on real bars; no direction; 0 with no lower shadow.
    Warm-up: 1 row ("range", "close"); base_period + exclude_current rows ("mean_range").
    NaN: a NaN in any value read gives NaN; with "close" a close[t] not above 0 gives NaN (never on real bars).
    Building raises for relative_to other than "range", "close" or "mean_range", base_period < 1, or
    exclude_current not 0 or 1.

    WHY THIS CANNOT LEAK: it reads the open, high, low and close of bar t (the last row of data) and, with
    "mean_range", the high and low of the base rows t-exclude_current-base_period+1 .. t-exclude_current, all at
    or before bar t.
    """

    def __init__(self, name="LowerWick", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.relative_to = self.parameters.get("relative_to", "range")
        if self.relative_to not in ("range", "close", "mean_range"):
            raise ValueError(
                f"LowerWickComponent: relative_to must be 'range', 'close' or 'mean_range', got {self.relative_to!r}")
        self.base_period = int(self.parameters.get("base_period", 30))
        if self.base_period < 1:
            raise ValueError(f"LowerWickComponent: base_period must be >= 1, got {self.base_period}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(f"LowerWickComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data["open"].iloc[-1])
        h = float(data["high"].iloc[-1])
        l = float(data["low"].iloc[-1])
        c = float(data["close"].iloc[-1])
        if np.isnan(o) or np.isnan(h) or np.isnan(l) or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = min(o, c) - l
        if self.relative_to == "range":
            rng = h - l
            value = 0.0 if rng == 0 else w / rng
        elif self.relative_to == "close":
            value = w / c * 100.0 if c > 0 else float("nan")
        else:
            n = len(data)
            stop = n - self.exclude_current
            start = stop - self.base_period
            hi = data["high"].iloc[start:stop].astype(float)
            lo = data["low"].iloc[start:stop].astype(float)
            if hi.isna().any() or lo.isna().any():
                value = float("nan")
            else:
                b = float((hi - lo).mean())
                value = 0.0 if b == 0 else w / b
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"lower_wick": w, "relative_to": self.relative_to}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.relative_to == "mean_range":
            return self.base_period + self.exclude_current
        return 1
```

```python hand
def hand(df, params):
    rel = params.get("relative_to", "range")
    bp = int(params.get("base_period", 30))
    ex = int(params.get("exclude_current", 0))
    o = [float(x) for x in list(df["open"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    for x in (o[t], h[t], l[t], c[t]):
        if x != x:
            return float("nan")
    body_bottom = o[t] if o[t] < c[t] else c[t]
    shadow = body_bottom - l[t]
    if rel == "range":
        r = h[t] - l[t]
        if r == 0:
            return 0.0
        return shadow / r
    if rel == "close":
        if not c[t] > 0:
            return float("nan")
        return shadow / c[t] * 100.0
    # mean_range: bars t-ex-bp+1 .. t-ex
    total = 0.0
    for k in range(bp):
        i = t - ex - k
        if h[i] != h[i] or l[i] != l[i]:
            return float("nan")
        total = total + (h[i] - l[i])
    b = total / bp
    if b == 0:
        return 0.0
    return shadow / b
```

classing: {"information": "price", "reading": "agitation", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the length of bar t's lower shadow (body bottom minus low), in mean bar ranges over the last base_period bars"}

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
  File "old_strategy_components.py", line 2497, in __init__
ValueError: LowerWickComponent: relative_to must be 'range' or 'close', got 'mean_range'

## attempt 2

answer: built
class: LowerWickComponent
settings: {"relative_to": "range", "base_period": 20, "exclude_current": 0}
reason: No component divides the lower shadow by a mean of past bar ranges. `LowerWickComponent` "range" divides it by bar t's own range, which is the mean range over a window of one bar ending at t. So the wished base is the same "range" base with a window: two new settings, `base_period` (default 1) and `exclude_current` (default 0). At their defaults the class gives exactly today's output, and "close" is unchanged. A new `relative_to` value would be a second spelling of the same base, and the check builds the old class with every old key of the wished settings, so it rejected "mean_range".

table: Hedges and filters
row: | `LowerWickComponent` | `relative_to` ("range"), `base_period` (1), `exclude_current` (0) | W = min(open[t], close[t]) − low[t]. "range": W / B, B = mean(high[i] − low[i]) over i = t-`exclude_current`-`base_period`+1 .. t-`exclude_current` (`exclude_current` 0: bar t included; 1: bars t-`base_period` .. t-1), 0.0 when B = 0; at the defaults B = high[t] − low[t], the original output. "close": W / close[t] x 100 (`base_period`, `exclude_current` not read). With "range", `base_period` 20, `exclude_current` 0: (min(open[t], close[t]) − low[t]) / mean(high[i] − low[i], i = t-19 .. t) | "range" at the defaults: 0 to 1. "range" with `base_period` above 1: 0 and up, at most `base_period` with `exclude_current` 0 (the mean includes bar t's range), unbounded above with 1. "close": 0 and up. Never negative on real bars; no direction; 0 when the bar has no lower shadow, growing linearly as the shadow lengthens | graded | "range": share of the bar's range at the defaults, mean bar ranges with `base_period` above 1 or `exclude_current` 1. "close": percent of the close | `base_period` + `exclude_current` with "range" (1 at the defaults; 20 at the wished settings); 1 with "close" | open, high, low, close of bar t; with "range" also high and low of the base rows. A NaN in any value read gives NaN. With "close", a close[t] not above 0 gives NaN (never on real bars). B = 0 reads 0.0 (a zero range at the defaults; `base_period` zero-range bars in a row otherwise, never on real bars). These settings raise when the component is built: `relative_to` other than "range" or "close", `base_period` not an integer >= 1, `exclude_current` not 0 or 1 | stateless. `base_period` 1 with `exclude_current` 0 (the defaults) is the original output, unchanged. The base window widens the bar's own range into its mean over `base_period` bars, the base of `UpperWickComponent` "mean_range". With `exclude_current` 1, bar t's own range cannot raise its base. Continuous in the prices. On 1d bars the wished settings give the day's lower shadow in 20-day mean daily ranges. The counterpart of `UpperWickComponent`. No `scaling_factor`: scale it with transforms |

```python class
class LowerWickComponent(SubStrategyComponent):
    """
    The bar's lower shadow, against a range base or the price:

        W = min(open[t], close[t]) - low[t]
        relative_to = "range" (default):
            B = mean(high[i] - low[i]) over i = t - exclude_current - base_period + 1 .. t - exclude_current
                exclude_current 0 (default): bars t-base_period+1 .. t, bar t included
                exclude_current 1:           bars t-base_period .. t-1, bar t excluded
            raw_value = W / B, 0.0 when B = 0
            base_period 1, exclude_current 0 (defaults): B = high[t] - low[t], the original output, unchanged
            base_period 20, exclude_current 0: W / mean(high[i] - low[i], i = t-19 .. t)
        relative_to = "close":
            raw_value = W / close[t] x 100 (base_period and exclude_current are not read)

    Range and sign: never negative on real bars; no direction. "range" at the defaults is 0 to 1; with
    base_period above 1 it is 0 and up, at most base_period with exclude_current 0 (the mean includes bar t's
    range), unbounded above with exclude_current 1. "close" is 0 and up. 0 when the bar has no lower shadow,
    growing linearly as the shadow lengthens.
    Warm-up: base_period + exclude_current rows with "range" (1 at the defaults), 1 row with "close".
    NaN: a NaN open, high, low or close on bar t, or a NaN high or low in the base rows, gives NaN. With "close",
    a close[t] not above 0 gives NaN (never on real bars). B = 0 reads 0.0.

    WHY THIS CANNOT LEAK: it reads the open, high, low and close of bar t (the last row of data) and, with
    "range", the high and low of the base rows t-exclude_current-base_period+1 .. t-exclude_current, all at or
    before bar t; no later row exists in data.

    Building the component raises for a relative_to other than "range" or "close", a base_period that is not an
    integer >= 1, or an exclude_current other than 0 or 1.
    """

    def __init__(self, name="LowerWick", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        rt = self.parameters.get("relative_to", "range")
        if rt not in ("range", "close"):
            raise ValueError(f"LowerWickComponent: relative_to must be 'range' or 'close', got {rt!r}")
        self.relative_to = rt
        bp = self.parameters.get("base_period", 1)
        if isinstance(bp, bool):
            raise ValueError(f"LowerWickComponent: base_period must be an integer >= 1, got {bp!r}")
        try:
            bp_int = int(bp)
        except (TypeError, ValueError):
            raise ValueError(f"LowerWickComponent: base_period must be an integer >= 1, got {bp!r}")
        if bp_int != bp or bp_int < 1:
            raise ValueError(f"LowerWickComponent: base_period must be an integer >= 1, got {bp!r}")
        self.base_period = bp_int
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(f"LowerWickComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data["open"].iloc[-1])
        h = float(data["high"].iloc[-1])
        lo = float(data["low"].iloc[-1])
        c = float(data["close"].iloc[-1])
        if np.isnan(o) or np.isnan(h) or np.isnan(lo) or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = min(o, c) - lo
        if self.relative_to == "close":
            if not c > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float(w / c * 100.0)
            self.confidence = 1.0
            self.debug_info = {"wick": w, "close": c}
            return
        n = len(data)
        stop = n - self.exclude_current
        start = stop - self.base_period
        highs = data["high"].iloc[start:stop].astype(float).to_numpy()
        lows = data["low"].iloc[start:stop].astype(float).to_numpy()
        if np.isnan(highs).any() or np.isnan(lows).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        b = float(np.sum(highs - lows)) / self.base_period
        self._raw_value = 0.0 if b == 0 else float(w / b)
        self.confidence = 1.0
        self.debug_info = {"wick": w, "base_range": b, "base_period": self.base_period,
                           "exclude_current": self.exclude_current}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.relative_to == "close":
            return 1
        return self.base_period + self.exclude_current
```

```python hand
def hand(df, params):
    rt = params.get("relative_to", "range")
    bp = int(params.get("base_period", 1))
    ex = int(params.get("exclude_current", 0))
    op = [float(x) for x in list(df["open"])]
    hi = [float(x) for x in list(df["high"])]
    lo = [float(x) for x in list(df["low"])]
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1
    for x in (op[t], hi[t], lo[t], cl[t]):
        if x != x:
            return float("nan")
    body_low = op[t] if op[t] < cl[t] else cl[t]
    wick = body_low - lo[t]
    if rt == "close":
        if not cl[t] > 0:
            return float("nan")
        return wick / cl[t] * 100.0
    # base rows: t-ex-bp+1 .. t-ex
    total = 0.0
    for k in range(bp):
        i = t - ex - k
        if hi[i] != hi[i] or lo[i] != lo[i]:
            return float("nan")
        total = total + (hi[i] - lo[i])
    mean_range = total / bp
    if mean_range == 0:
        return 0.0
    return wick / mean_range
```

classing: {"information": "price", "reading": "agitation", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the bar's lower shadow (low rejected within the bar) in mean bar ranges over base_period bars; at the defaults its share of the bar's own range"}

checks:
LowerWickComponent: every check passed
the bot's suite: = 1699 passed, 16 skipped, 75 deselected, 95636 warnings in 135.70s (0:02:15) ==
