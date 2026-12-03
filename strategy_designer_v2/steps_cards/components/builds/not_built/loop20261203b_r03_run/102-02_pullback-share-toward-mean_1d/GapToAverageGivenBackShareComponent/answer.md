# not built: loop20261203b_r03_run | 102-02_pullback-share-toward-mean_1d | GapToAverageGivenBackShareComponent

## attempt 1

answer: built
class: LowToAverageClosedShareComponent
settings: {"extreme": "high", "low_period": 20, "ma_period": 200, "cap": null}

reason: The wished quantity is the share of the gap between a recent extreme and the 200-bar SMA that the close covers, so it is the same measure as `LowToAverageClosedShareComponent` measured from the high instead of the low. That class only reads the low and caps its value at 1, while the wish needs the 20-bar high and no cap (the value exceeds 1 below the mean on real bars). So the class is rewritten with an `extreme` setting and a `cap` setting whose defaults ("low", 1.0) keep today's output.

table: Directional components
row: | `LowToAverageClosedShareComponent` | `low_period` (10), `ma_period` (200), `extreme` ("low"), `cap` (1.0) | M = mean(close[t-`ma_period`+1 .. t]). `extreme` "low": L = min(low[t-`low_period`+1 .. t]), x = (close[t] − L) / (M − L) when M > L. `extreme` "high": H = max(high[t-`low_period`+1 .. t]), x = (H − close[t]) / (H − M) when H > M. Bar t is included in both windows. Output: min(`cap`, max(0, x)), or max(0, x) with `cap` none. It is 0.0 when the gap is not above 0. At the wished settings: (max(high[t-19..t]) − close[t]) / (max(high[t-19..t]) − SMA200) when that high is above the SMA, else 0 | "low", `cap` 1: 0 to 1. It is 0 at the low and rises to 1 as the close climbs to the SMA; it grows with a rise. "high", `cap` none: 0 and up, unbounded above. It is 0 at the high, 1 at the SMA and above 1 below it; it grows with a fall. Never negative | graded | dimensionless (share of the extreme-to-average gap) | max(`low_period`, `ma_period`) (200) | low ("low") or high ("high") over the last `low_period` rows; close over the last `ma_period` rows. A NaN among them gives NaN. These settings raise when the component is built: `low_period` < 1, `ma_period` < 2, `extreme` other than "low" or "high", `cap` not none and not a number above 0 | Stateless. `extreme` "low" with `cap` 1.0 (the defaults) is the original output, unchanged. `low_period` is the window of the extreme on either side. "high" is the share of the high-to-average gap given back. No config step gives it: `negate` of "low" is not it. It is continuous in the prices while the gap is above 0. It jumps to 0 where the gap closes; with "high" it grows without bound as H nears M from above. `cap` none removes the clip at 1, which a `clip` cannot restore. Ignores the open and the volume. No `scaling_factor`: scale it with transforms |

```python class
class LowToAverageClosedShareComponent(SubStrategyComponent):
    """
    Share of the gap between a recent extreme and the moving average covered by the close, on bar t:

        M = mean(close[t - ma_period + 1 .. t])                           (bar t included)
        extreme = "low" (default):  L = min(low[t - low_period + 1 .. t])
                                    x = (close[t] - L) / (M - L)    when M > L, else output 0.0
        extreme = "high":           H = max(high[t - low_period + 1 .. t])
                                    x = (H - close[t]) / (H - M)    when H > M, else output 0.0
        cap = 1.0 (default):  raw_value = min(cap, max(0, x))
        cap = None:           raw_value = max(0, x)

    Range and sign: never negative. With "low" and cap 1, it is 0 to 1: 0 at the low, 1 at or above the
    average, and it grows with a rise. With "high" and cap None, it is 0 and up: 0 at the high, 1 at the
    average, above 1 below it, and it grows with a fall. It is 0.0 when the gap is not above 0.
    The defaults (extreme "low", cap 1.0) are the original output, unchanged.
    Warm-up: max(low_period, ma_period) rows, bar t included.
    NaN: a NaN low ("low") or high ("high") in the extreme window, or a NaN close in the average window,
    gives NaN.

    WHY THIS CANNOT LEAK: it reads only the low or high of the last low_period rows and the close of the last
    ma_period rows of data, all at or before bar t (the last row).
    """

    def __init__(self, name="LowToAverageClosedShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.low_period = int(self.parameters.get("low_period", 10))
        if self.low_period < 1:
            raise ValueError(f"LowToAverageClosedShareComponent: low_period must be >= 1, got {self.low_period}")
        self.ma_period = int(self.parameters.get("ma_period", 200))
        if self.ma_period < 2:
            raise ValueError(f"LowToAverageClosedShareComponent: ma_period must be >= 2, got {self.ma_period}")
        self.extreme = self.parameters.get("extreme", "low")
        if self.extreme not in ("low", "high"):
            raise ValueError(f"LowToAverageClosedShareComponent: extreme must be 'low' or 'high', got {self.extreme!r}")
        cap = self.parameters.get("cap", 1.0)
        if cap is None:
            self.cap = None
        else:
            if isinstance(cap, bool) or not isinstance(cap, (int, float)) or not float(cap) > 0:
                raise ValueError(f"LowToAverageClosedShareComponent: cap must be None or a number above 0, got {cap!r}")
            self.cap = float(cap)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float)
        c = float(close.iloc[-1])
        m_win = close.iloc[-self.ma_period:]
        col = 'low' if self.extreme == "low" else 'high'
        ext = data[col].astype(float).iloc[-self.low_period:]
        if m_win.isna().any() or ext.isna().any() or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        m = float(m_win.mean())
        if self.extreme == "low":
            e = float(ext.min())
            gap = m - e
            x = (c - e) / gap if gap > 0 else None
        else:
            e = float(ext.max())
            gap = e - m
            x = (e - c) / gap if gap > 0 else None
        if x is None:
            value = 0.0
        else:
            value = max(0.0, x)
            if self.cap is not None:
                value = min(self.cap, value)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'extreme_level': e, 'average': m, 'gap': gap, 'extreme': self.extreme, 'cap': self.cap}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.low_period, self.ma_period)
```

```python hand
def hand(df, params):
    lp = int(params.get("low_period", 10))
    mp = int(params.get("ma_period", 200))
    extreme = params.get("extreme", "low")
    cap = params.get("cap", 1.0)
    closes = [float(x) for x in list(df["close"])]
    lows = [float(x) for x in list(df["low"])]
    highs = [float(x) for x in list(df["high"])]
    t = len(closes) - 1
    c = closes[t]
    avg_vals = [closes[t - k] for k in range(mp)]
    if extreme == "low":
        ext_vals = [lows[t - k] for k in range(lp)]
    else:
        ext_vals = [highs[t - k] for k in range(lp)]
    for v in avg_vals + ext_vals + [c]:
        if v != v:
            return float("nan")
    total = 0.0
    for v in avg_vals:
        total = total + v
    m = total / mp
    if extreme == "low":
        e = ext_vals[0]
        for v in ext_vals:
            if v < e:
                e = v
        if not m - e > 0:
            return 0.0
        x = (c - e) / (m - e)
    else:
        e = ext_vals[0]
        for v in ext_vals:
            if v > e:
                e = v
        if not e - m > 0:
            return 0.0
        x = (e - c) / (e - m)
    if x < 0:
        x = 0.0
    if cap is not None and x > float(cap):
        x = float(cap)
    return x
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "share of the gap between the 20-bar high and the 200-bar SMA given back by the close (extreme=low:+1, extreme=high:-1)"}

checks:
the standard checks:
Traceback (most recent call last):
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 275, in <module>
    main()
    ~~~~^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 252, in main
    spec = load_spec(args.spec)
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 234, in load_spec
    spec.loader.exec_module(mod)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
  File "<frozen importlib._bootstrap_external>", line 1027, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/user/trading-bot/trading-bot/tests/built_components/LowToAverageClosedShareComponent.py", line 3, in <module>
    SETTINGS = [{}, {"low_period": 10, "ma_period": 200}, {"extreme": "high", "low_period": 20, "ma_period": 200, "cap": null}]
                                                                                                                         ^^^^
NameError: name 'null' is not defined

## attempt 2

answer: built
class: LowToAverageClosedShareComponent
settings: {"low_period": 20, "ma_period": 200, "extreme": "high", "cap": "none"}
reason: `LowToAverageClosedShareComponent` already computes the share of the gap between a recent extreme and the long SMA that the close has covered, but only from the low and clipped at 1. The wish is the same measure taken from the 20-bar high and left unclipped. Values above 1, with the close under its SMA while H > M, occur on real bars, so two settings are added: `extreme` (default "low") and `cap` (default 1.0; "none" removes it, so no null value is needed). The defaults keep today's output exactly.

table: Directional components
row: | `LowToAverageClosedShareComponent` | `low_period` (10), `ma_period` (200), `extreme` ("low"), `cap` (1.0) | M = mean(close[t-`ma_period`+1 .. t]), bar t included. `extreme` "low": E = min(low[t-`low_period`+1 .. t]), x = (close[t] − E) / (M − E) when M > E, else 0.0. `extreme` "high": E = max(high[t-`low_period`+1 .. t]), x = (E − close[t]) / (E − M) when E > M, else 0.0. Output: min(max(0, x), `cap`), or max(0, x) with `cap` "none". With `low_period` 20, `ma_period` 200, "high", "none": (max(high[t-19..t]) − close[t]) / (max(high[t-19..t]) − SMA200) when that high is above SMA200, else 0 | "low", `cap` 1: 0 to 1, never negative. It is 0 at the `low_period`-bar low, rises linearly to 1 at the SMA and stays at 1 above it, and grows with a rise. "high", `cap` "none": 0 and up, unbounded above, never negative on real bars (close <= the window's high). It is 0 at the `low_period`-bar high, 1 at the SMA, above 1 below it, and grows with a fall. Both are 0 when the SMA is not strictly inside the gap from the extreme | graded | dimensionless (share of the extreme-to-average gap covered) | max(`low_period`, `ma_period`) (200) | low ("low") or high ("high"), last `low_period` rows; close, last `ma_period` rows. A NaN among them gives NaN. These settings raise when the component is built: `low_period` < 1, `ma_period` < 2, `extreme` other than "low" or "high", `cap` neither "none" nor a finite number above 0 | stateless. `extreme` "low" with `cap` 1.0 (the defaults) is the original output, unchanged. "high" measures the pullback from the recent high toward the average, which `negate` cannot give, hence the setting. `cap` "none" keeps values beyond the average, which a `clip` cannot restore, hence the setting. `low_period` is the extreme's window on either side. Continuous in the prices while the gap is above 0. It jumps to 0 where the gap closes, and grows without bound as the gap nears 0 with `cap` "none". Ignores the open and the volume. No `scaling_factor`: scale it with transforms |

```python class
class LowToAverageClosedShareComponent(SubStrategyComponent):
    """
    Share of the gap between a recent extreme and the long simple average that the close has covered:

        M = mean(close[t - ma_period + 1 .. t])                          (bar t included)
        extreme = "low" (default):  E = min(low[t - low_period + 1 .. t])
                                    x = (close[t] - E) / (M - E)   when M > E, else 0.0
        extreme = "high":           E = max(high[t - low_period + 1 .. t])
                                    x = (E - close[t]) / (E - M)   when E > M, else 0.0
        raw_value = min(max(0, x), cap)      (cap = 1.0 default)
        raw_value = max(0, x)                (cap = "none")

    The defaults (extreme "low", cap 1.0) give the original output, unchanged.
    With low_period 20, ma_period 200, extreme "high" and cap "none", the output is the share of the gap
    from the 20-bar high down to the 200-bar SMA that the close has given back. It is 0 at the high,
    1 at the SMA and above 1 below it.

    Range & sign: never negative. "low" with cap 1 runs 0 to 1. "high" with cap "none" is 0 and up,
    unbounded above. Graded, continuous in the prices while the gap is above 0.
    Warm-up: max(low_period, ma_period) rows, bar t included.
    NaN: a NaN in the extreme's window or among the closes read gives NaN.
    Building the component raises for low_period < 1, ma_period < 2, an extreme other than "low" or
    "high", or a cap that is neither "none" nor a finite number above 0.

    WHY THIS CANNOT LEAK: it reads only the last max(low_period, ma_period) rows of data, which end at
    bar t (the last row): close over the last ma_period rows, and low or high over the last
    low_period rows.
    """

    def __init__(self, name="LowToAverageClosedShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.low_period = int(self.parameters.get("low_period", 10))
        if self.low_period < 1:
            raise ValueError(f"LowToAverageClosedShareComponent: low_period must be >= 1, got {self.low_period}")
        self.ma_period = int(self.parameters.get("ma_period", 200))
        if self.ma_period < 2:
            raise ValueError(f"LowToAverageClosedShareComponent: ma_period must be >= 2, got {self.ma_period}")
        self.extreme = self.parameters.get("extreme", "low")
        if self.extreme not in ("low", "high"):
            raise ValueError(f"LowToAverageClosedShareComponent: extreme must be 'low' or 'high', got {self.extreme!r}")
        cap = self.parameters.get("cap", 1.0)
        if isinstance(cap, str):
            if cap != "none":
                raise ValueError(f"LowToAverageClosedShareComponent: cap must be 'none' or a number > 0, got {cap!r}")
            self.cap = None
        else:
            if isinstance(cap, bool):
                raise ValueError(f"LowToAverageClosedShareComponent: cap must be 'none' or a number > 0, got {cap!r}")
            try:
                cap_f = float(cap)
            except (TypeError, ValueError):
                raise ValueError(f"LowToAverageClosedShareComponent: cap must be 'none' or a number > 0, got {cap!r}")
            if not np.isfinite(cap_f) or not cap_f > 0:
                raise ValueError(f"LowToAverageClosedShareComponent: cap must be 'none' or a number > 0, got {cap!r}")
            self.cap = cap_f
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data['close'].astype(float).iloc[-self.ma_period:].to_numpy()
        c = float(data['close'].astype(float).iloc[-1])
        if self.extreme == "low":
            ext_vals = data['low'].astype(float).iloc[-self.low_period:].to_numpy()
        else:
            ext_vals = data['high'].astype(float).iloc[-self.low_period:].to_numpy()
        if np.isnan(closes).any() or np.isnan(ext_vals).any() or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        m = float(closes.mean())
        if self.extreme == "low":
            e = float(ext_vals.min())
            gap = m - e
            num = c - e
        else:
            e = float(ext_vals.max())
            gap = e - m
            num = e - c
        if gap > 0:
            x = max(0.0, num / gap)
            if self.cap is not None:
                x = min(x, self.cap)
        else:
            x = 0.0
        self._raw_value = float(x)
        self.confidence = 1.0
        self.debug_info = {'extreme_level': e, 'average': m, 'gap': gap, 'extreme': self.extreme}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.low_period, self.ma_period)
```

```python hand
def hand(df, params):
    lp = int(params.get("low_period", 10))
    mp = int(params.get("ma_period", 200))
    extreme = params.get("extreme", "low")
    cap = params.get("cap", 1.0)
    close = [float(x) for x in list(df["close"])]
    t = len(close) - 1
    if extreme == "low":
        col = [float(x) for x in list(df["low"])]
    else:
        col = [float(x) for x in list(df["high"])]
    window = [col[t - k] for k in range(lp)]
    ma_closes = [close[t - k] for k in range(mp)]
    for v in window + ma_closes:
        if v != v:
            return float("nan")
    total = 0.0
    for v in ma_closes:
        total = total + v
    m = total / mp
    c = close[t]
    if extreme == "low":
        e = window[0]
        for v in window:
            if v < e:
                e = v
        gap = m - e
        num = c - e
    else:
        e = window[0]
        for v in window:
            if v > e:
                e = v
        gap = e - m
        num = e - c
    if not gap > 0:
        return 0.0
    x = num / gap
    if x < 0:
        x = 0.0
    if cap != "none":
        if x > float(cap):
            x = float(cap)
    return x
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "share of the gap from the 20-bar high down to the 200-bar SMA that the close has given back (0 at the high, 1 at the SMA, above 1 below it); the class row keeps extreme=low:+1, the new rule is extreme=high:-1"}

refused: the class must not import anything

## attempt 3

answer: built
class: LowToAverageClosedShareComponent
settings: {"low_period": 20, "ma_period": 200, "extreme": "high", "cap": null}
reason: `LowToAverageClosedShareComponent` already computes this measure: the share of the gap between a short-window extreme and the `ma_period` closing SMA that the close has covered. It reads only the low side and caps the share at 1. The wish needs the high side, with H = max(high), (H − close) / (H − M), and no cap, so the share keeps growing below the mean. This adds two settings, `extreme` and `cap`, whose defaults ("low", 1.0) keep today's output exactly.

table: Directional components
row: | `LowToAverageClosedShareComponent` | `low_period` (10), `ma_period` (200), `extreme` ("low"), `cap` (1.0) | L = min(low[t-`low_period`+1 .. t]) (`extreme` "low") or H = max(high[t-`low_period`+1 .. t]) (`extreme` "high"); M = mean(close[t-`ma_period`+1 .. t]), bar t included in both. "low": x = max(0, (close[t] − L) / (M − L)) when M > L, else 0.0. "high": x = max(0, (H − close[t]) / (H − M)) when H > M, else 0.0. Output min(x, `cap`), or x when `cap` is none. With `low_period` 20, `ma_period` 200, "high", `cap` none: (max(high[t-19..t]) − close[t]) / (max(high[t-19..t]) − mean(close[t-199..t])) when the high is above the mean, else 0 | 0 to `cap` (0 to 1 at the default), never negative; with `cap` none 0 and up, unbounded above. "low": 0 with the close at the low, 1 at the SMA, grows with a rise. "high": 0 with the close at the high, 1 at the SMA, grows with a fall (above 1 below the SMA when uncapped). 0 when the SMA is on the wrong side of the extreme | graded | dimensionless (share of the extreme-to-average gap covered) | max(`low_period`, `ma_period`) (200) | low ("low") or high ("high") over the last `low_period` rows, close over the last `ma_period` rows. A NaN among them gives NaN. These settings raise when the component is built: `low_period` < 1, `ma_period` < 2, `extreme` other than "low" or "high", `cap` set and not a number above 0 | stateless. `extreme` "low" with `cap` 1.0 (the defaults) is the original output, unchanged. "high" is the give-back from the `low_period`-bar high toward the SMA; no config step gives it (`negate` of the low-side share is not it), hence the setting. `cap` none lets the share pass 1 beyond the SMA; a `clip` on the output cannot undo the cap, hence the setting. `low_period` is the extreme's window on either side. Continuous in the prices while the gap is above 0; jumps to 0 where the SMA crosses the extreme. Ignores the open and the volume. Rule: `extreme=high:-1`. No `scaling_factor`: scale it with transforms |

```python class
class LowToAverageClosedShareComponent(SubStrategyComponent):
    """
    Share of the gap between a short-window extreme and the long closing SMA that the close has covered:

        M = mean(close[t-ma_period+1 .. t])                    (bar t included)
        extreme = "low" (default):  L = min(low[t-low_period+1 .. t])
                                    x = max(0, (close[t] - L) / (M - L)) when M > L, else 0.0
        extreme = "high":           H = max(high[t-low_period+1 .. t])
                                    x = max(0, (H - close[t]) / (H - M)) when H > M, else 0.0
        cap = 1.0 (default): raw_value = min(x, cap);  cap = None: raw_value = x

    The defaults (extreme "low", cap 1.0) give min(1, max(0, (close - L) / (M - L))), the original output,
    unchanged. With low_period 20, ma_period 200, extreme "high" and cap None the output is
    (max(high[t-19..t]) - close[t]) / (max(high[t-19..t]) - mean(close[t-199..t])) when the high is above the mean:
    0 at the 20-bar high, 1 at the 200-bar mean, growing as the close gives back more of the gap.
    Range: 0 to cap (0 to 1 at the default), never negative; unbounded above with cap None.
    "low" grows with a rise, "high" with a fall.
    Warm-up: max(low_period, ma_period) rows, bar t included.
    NaN: a NaN low (or high) in the last low_period rows, or a NaN close in the last ma_period rows, gives NaN.
    Building the component raises for low_period < 1, ma_period < 2, an extreme other than "low" or "high",
    or a cap that is set and not a number above 0.

    WHY THIS CANNOT LEAK: it reads only the last low_period rows of `low` (or `high`) and the last ma_period rows
    of `close`, all at or before bar t (the last row of data).
    """

    def __init__(self, name="LowToAverageClosedShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.low_period = int(self.parameters.get("low_period", 10))
        if self.low_period < 1:
            raise ValueError(f"LowToAverageClosedShareComponent: low_period must be >= 1, got {self.low_period}")
        self.ma_period = int(self.parameters.get("ma_period", 200))
        if self.ma_period < 2:
            raise ValueError(f"LowToAverageClosedShareComponent: ma_period must be >= 2, got {self.ma_period}")
        self.extreme = self.parameters.get("extreme", "low")
        if self.extreme not in ("low", "high"):
            raise ValueError(f"LowToAverageClosedShareComponent: extreme must be 'low' or 'high', got {self.extreme!r}")
        cap = self.parameters.get("cap", 1.0)
        if cap is None:
            self.cap = None
        else:
            if isinstance(cap, bool) or not isinstance(cap, (int, float)) or not float(cap) > 0:
                raise ValueError(f"LowToAverageClosedShareComponent: cap must be None or a number > 0, got {cap!r}")
            self.cap = float(cap)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        col = "low" if self.extreme == "low" else "high"
        ext = data[col].astype(float).iloc[n - self.low_period:].to_numpy()
        closes = data["close"].astype(float).iloc[n - self.ma_period:].to_numpy()
        c = float(data["close"].astype(float).iloc[-1])
        if np.isnan(ext).any() or np.isnan(closes).any() or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        m = float(closes.mean())
        if self.extreme == "low":
            x_ext = float(ext.min())
            gap = m - x_ext
            num = c - x_ext
        else:
            x_ext = float(ext.max())
            gap = x_ext - m
            num = x_ext - c
        if not gap > 0:
            value = 0.0
        else:
            value = max(0.0, num / gap)
            if self.cap is not None:
                value = min(value, self.cap)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'extreme_level': x_ext, 'sma': m, 'gap': gap, 'extreme': self.extreme, 'cap': self.cap}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.low_period, self.ma_period)
```

```python hand
def hand(df, params):
    lp = int(params.get("low_period", 10))
    mp = int(params.get("ma_period", 200))
    extreme = params.get("extreme", "low")
    cap = params.get("cap", 1.0)
    closes = [float(x) for x in list(df["close"])]
    lows = [float(x) for x in list(df["low"])]
    highs = [float(x) for x in list(df["high"])]
    t = len(closes) - 1
    side = lows if extreme == "low" else highs
    win = [side[t - k] for k in range(lp)]
    cwin = [closes[t - k] for k in range(mp)]
    for x in win + cwin:
        if x != x:
            return float("nan")
    total = 0.0
    for x in cwin:
        total = total + x
    m = total / mp
    c = closes[t]
    if extreme == "low":
        lev = win[0]
        for x in win:
            if x < lev:
                lev = x
        gap = m - lev
        num = c - lev
    else:
        lev = win[0]
        for x in win:
            if x > lev:
                lev = x
        gap = lev - m
        num = lev - c
    if not gap > 0:
        return 0.0
    share = num / gap
    if share < 0:
        share = 0.0
    if cap is not None and share > float(cap):
        share = float(cap)
    return share
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "share of the gap between the 20-bar high and the 200-bar closing SMA that the close has given back, uncapped"}

checks:
the standard checks:
Traceback (most recent call last):
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 275, in <module>
    main()
    ~~~~^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 252, in main
    spec = load_spec(args.spec)
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 234, in load_spec
    spec.loader.exec_module(mod)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
  File "<frozen importlib._bootstrap_external>", line 1027, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/user/trading-bot/trading-bot/tests/built_components/LowToAverageClosedShareComponent.py", line 3, in <module>
    SETTINGS = [{}, {"low_period": 10, "ma_period": 200}, {"low_period": 20, "ma_period": 200, "extreme": "high", "cap": null}]
                                                                                                                         ^^^^
NameError: name 'null' is not defined
