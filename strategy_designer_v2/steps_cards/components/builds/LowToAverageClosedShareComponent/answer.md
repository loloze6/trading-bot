# LowToAverageClosedShareComponent: loop20261203b_r06_run | 102-02_pullback-share-toward-mean_1d | PullbackShareOfHighToAverageGap

## attempt 1

answer: built
class: LowToAverageClosedShareComponent
settings: {"low_period": 20, "ma_period": 200, "extreme": "high", "source": "close", "cap": null}
reason: The wish is the share of the gap between a recent extreme and the SMA that the close has travelled. `LowToAverageClosedShareComponent` already computes this from the `low_period`-bar low; here the extreme is the 20-day closing high instead, so by rule 1 it is the same measure with another base. Three settings are missing, and each changes the output on real bars: the high extreme, closes as the source of that extreme, and lifting the clip at 1 (the wish needs values above 1 below the mean). Their defaults keep today's output exactly.

table: Directional components
row: | `LowToAverageClosedShareComponent` | `low_period` (10), `ma_period` (200), `extreme` ("low"), `source` ("extreme"), `cap` (1.0) | X = the extreme over bars t-`low_period`+1 .. t (bar t included). With `extreme` "low", X is the minimum; with "high", it is the maximum. Its values are taken from the bar's extreme on that side (`source` "extreme": the `low` column for "low", the `high` column for "high") or from the close (`source` "close"). M = mean(close[t-`ma_period`+1 .. t]), bar t included. x = max(0, (close[t] − X) / (M − X)) when M lies on the far side of X (M > X for "low", M < X for "high"), else 0.0. The output is min(x, `cap`), or x when `cap` is null. With "high", "close", `low_period` 20, `ma_period` 200 and `cap` null, the output is (max(close[t-19..t]) − close[t]) / (max(close[t-19..t]) − SMA200), and 0 when that high is at or below the SMA | Defaults: 0 to 1, never negative. It is 0 at the low and 1 at or above the SMA. With `cap` null it is 0 and up, unbounded above, and goes past 1 beyond the SMA. "low" grows with a rise. "high" is 0 at the high, 1 with the close at the SMA and above 1 below it; it grows with a fall | graded | dimensionless (share of the extreme-to-average gap travelled) | max(`low_period`, `ma_period`) (200) | low ("low", "extreme") or high ("high", "extreme") over the last `low_period` rows, or the closes with "close"; closes over the last `ma_period` rows. A NaN among them gives NaN. These settings raise when the component is built: `low_period` < 1, `ma_period` < 2, `extreme` other than "low" or "high", `source` other than "extreme" or "close", and `cap` set but not a finite number above 0 | stateless. `extreme` "low", `source` "extreme" and `cap` 1 (the defaults) give the original output, unchanged. "high" measures the pullback from the recent high toward the average. No config step gives it, because `negate` of the low share is not it, hence the setting. `cap` null lifts the saturation at 1. It jumps to 0 where the average crosses the extreme. `low_period` names the extreme's window on either side. Ignores the open and the volume. No `scaling_factor`: scale it with transforms |

```python class
class LowToAverageClosedShareComponent(SubStrategyComponent):
    """
    Share of the gap between a recent extreme and the moving average that the close has travelled:

        X = extreme over bars t-low_period+1 .. t (bar t included)
            extreme "low" (default): X = min, extreme "high": X = max
            source "extreme" (default): values of the low column ("low") or the high column ("high")
            source "close": values of the close
        M = mean(close[t-ma_period+1 .. t]), bar t included
        x = max(0, (close[t] - X) / (M - X))  when M > X ("low") or M < X ("high"), else 0.0
        raw_value = min(x, cap)  (cap 1.0 by default); x when cap is None

    The defaults (extreme "low", source "extreme", cap 1) give the original output, unchanged:
    min(1, max(0, (close[t] - L) / (M - L))) when M > L, else 0.0.
    With extreme "high", source "close", low_period 20, ma_period 200 and cap None the value is
    (max(close[t-19..t]) - close[t]) / (max(close[t-19..t]) - SMA200), and 0 when that high is at or below the SMA.
    It is 0 at the 20-day closing high, 1 at the SMA, and above 1 below it.
    Range: 0 to cap (0 to 1 at the default); 0 and up, unbounded, with cap None. Never negative.
    "low" grows with a rise; "high" grows with a fall.
    Warm-up: max(low_period, ma_period) rows, bar t included.
    NaN: a NaN among the values read (extreme window, SMA closes, close[t]) gives NaN.

    WHY THIS CANNOT LEAK: it reads only the rows up to and including bar t (the last row of data): the last
    low_period rows of the low, high or close column and the last ma_period closes.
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
        self.source = self.parameters.get("source", "extreme")
        if self.source not in ("extreme", "close"):
            raise ValueError(
                f"LowToAverageClosedShareComponent: source must be 'extreme' or 'close', got {self.source!r}")
        cap = self.parameters.get("cap", 1.0)
        if cap is None or (isinstance(cap, str) and cap.lower() == "none"):
            self.cap = None
        else:
            if isinstance(cap, bool):
                raise ValueError(f"LowToAverageClosedShareComponent: cap must be a number above 0, got {cap!r}")
            try:
                cap_f = float(cap)
            except (TypeError, ValueError):
                raise ValueError(f"LowToAverageClosedShareComponent: cap must be a number above 0, got {cap!r}")
            if not np.isfinite(cap_f) or not cap_f > 0:
                raise ValueError(f"LowToAverageClosedShareComponent: cap must be a number above 0, got {cap!r}")
            self.cap = cap_f
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        if self.source == "close":
            win = close[-self.low_period:]
        else:
            col = "low" if self.extreme == "low" else "high"
            win = data[col].astype(float).to_numpy()[-self.low_period:]
        ma_win = close[-self.ma_period:]
        c = float(close[-1])
        if np.isnan(win).any() or np.isnan(ma_win).any() or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.extreme == "low":
            x_ref = float(win.min())
        else:
            x_ref = float(win.max())
        m = float(ma_win.mean())
        far_side = (m > x_ref) if self.extreme == "low" else (m < x_ref)
        if far_side:
            x = (c - x_ref) / (m - x_ref)
            x = max(0.0, x)
            if self.cap is not None:
                x = min(x, self.cap)
            value = float(x)
        else:
            value = 0.0
        self._raw_value = value
        self.confidence = 1.0
        self.debug_info = {"extreme_level": x_ref, "average": m, "extreme": self.extreme,
                           "source": self.source, "cap": self.cap}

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
    source = params.get("source", "extreme")
    cap = params.get("cap", 1.0)
    if isinstance(cap, str) and cap.lower() == "none":
        cap = None
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    if source == "close":
        col = closes
    elif extreme == "low":
        col = [float(x) for x in list(df["low"])]
    else:
        col = [float(x) for x in list(df["high"])]
    vals = [col[t - k] for k in range(lp)]
    avg_vals = [closes[t - k] for k in range(mp)]
    c = closes[t]
    for v in vals + avg_vals + [c]:
        if v != v:
            return float("nan")
    ref = vals[0]
    for v in vals:
        if extreme == "low":
            if v < ref:
                ref = v
        else:
            if v > ref:
                ref = v
    total = 0.0
    for v in avg_vals:
        total += v
    m = total / mp
    if extreme == "low":
        if not m > ref:
            return 0.0
        share = (c - ref) / (m - ref)
    else:
        if not m < ref:
            return 0.0
        share = (ref - c) / (ref - m)
    if share < 0.0:
        share = 0.0
    if cap is not None:
        cap = float(cap)
        if share > cap:
            share = cap
    return share
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "share of the gap from the 20-day closing high down to the 200-day SMA that the close has fallen through (extreme=high:-1, low:+1)"}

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
    SETTINGS = [{}, {"low_period": 10, "ma_period": 200}, {"low_period": 20, "ma_period": 200, "extreme": "high", "source": "close", "cap": null}]
                                                                                                                                            ^^^^
NameError: name 'null' is not defined

## attempt 2

answer: built
class: LowToAverageClosedShareComponent
settings: {"low_period": 20, "ma_period": 200, "extreme": "high", "source": "close", "cap": "none"}
reason: The wish is the share of the gap between a recent extreme and the SMA that the close has travelled, which is what `LowToAverageClosedShareComponent` measures from the low. It lacks three settings: measuring from the high (`extreme`), taking that extreme from closes (`source`), and leaving the share uncapped above 1 (`cap`). Each changes the output on real bars, and their defaults keep today's output exactly.

table: Directional components
row: | `LowToAverageClosedShareComponent` | `low_period` (10), `ma_period` (200), `extreme` ("low"), `source` ("extreme"), `cap` ("one") | M = mean(close[t-`ma_period`+1 .. t]), bar t included. X is the `low` column (`extreme` "low") or the `high` column (`extreme` "high") with `source` "extreme", and the close with `source` "close". `extreme` "low": E = min(X[t-`low_period`+1 .. t]), G = M − E, x = (close[t] − E) / G. `extreme` "high": E = max(X[t-`low_period`+1 .. t]), G = E − M, x = (E − close[t]) / G. The value is max(0, x), then min(1, that) with `cap` "one"; with `cap` "none" it is not capped. It is 0.0 when G is not above 0. With `low_period` 20, `ma_period` 200, "high", "close", "none": (max(close[t-19..t]) − close[t]) / (max(close[t-19..t]) − SMA200), 0 when that high is at or below the SMA | "low", `cap` "one": 0 to 1, never negative. It is 0 at the `low_period` low, rises linearly to 1 as the close climbs to the SMA, and grows with a rise. "high": 0 at the `low_period` high, 1 with the close at the SMA, and growing as the close falls toward it, so it grows with a fall. With `cap` "one" it stays at 1 at or below the SMA. With "none" it is above 1 below the SMA, unbounded above, and never negative. Every form is 0 when the extreme is on the wrong side of the SMA | graded | dimensionless (share of the extreme-to-average gap travelled) | max(`low_period`, `ma_period`) (200; 200 at the wished settings) | X (last `low_period` rows) and close (last `ma_period` rows). With `source` "close" it reads closes only. A NaN among the values read gives NaN. These settings raise when the component is built: `low_period` < 1, `ma_period` < 2, `extreme` other than "low" or "high", `source` other than "extreme" or "close", `cap` other than "one" or "none" | stateless. `extreme` "low" with `source` "extreme" and `cap` "one" (the defaults) is the original output, unchanged. `low_period` is the extreme's window on either side (its name is kept for existing configs). The value is continuous in the prices while G > 0, and it jumps to 0 where the SMA reaches the extreme. "high" is not the mirror of "low": it uses another base, and no config step gives it. Ignores the open and the volume. On 1d bars the wished settings give how far the close has pulled back from its 20-day closing high toward its 200-day SMA, as a share of that gap. No `scaling_factor`: scale it with transforms |

```python class
class LowToAverageClosedShareComponent(SubStrategyComponent):
    """
    Share of the gap between a recent extreme and the average that the close has travelled:

        M = mean(close[t-ma_period+1 .. t])                     (bar t included)
        X = low (extreme "low") or high (extreme "high") column with source "extreme"; close with source "close"
        extreme "low":  E = min(X[t-low_period+1 .. t]), G = M - E, x = (close[t] - E) / G
        extreme "high": E = max(X[t-low_period+1 .. t]), G = E - M, x = (E - close[t]) / G
        value = max(0, x); cap "one": min(1, value); cap "none": uncapped
        0.0 when G is not above 0.

    Defaults (extreme "low", source "extreme", cap "one") give the original output, unchanged:
    min(1, max(0, (close[t] - L) / (M - L))) when M > L, else 0.
    Range: cap "one" 0 to 1; cap "none" 0 and up, unbounded above (above 1 past the average). Never negative.
    "low" grows with a rise, "high" grows with a fall. Graded and continuous in the prices while G > 0.
    Warm-up: max(low_period, ma_period) rows, bar t included.
    NaN: a NaN among the X values or the closes read gives NaN.

    WHY THIS CANNOT LEAK: it reads only the last low_period rows of X (low, high or close) and the last
    ma_period closes, all at or before bar t, the last row of data.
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
        self.source = self.parameters.get("source", "extreme")
        if self.source not in ("extreme", "close"):
            raise ValueError(f"LowToAverageClosedShareComponent: source must be 'extreme' or 'close', got {self.source!r}")
        self.cap = self.parameters.get("cap", "one")
        if self.cap not in ("one", "none"):
            raise ValueError(f"LowToAverageClosedShareComponent: cap must be 'one' or 'none', got {self.cap!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float)
        if self.source == "close":
            col = close
        else:
            col = data["low" if self.extreme == "low" else "high"].astype(float)
        win = col.iloc[-self.low_period:].to_numpy(dtype=float)
        cwin = close.iloc[-self.ma_period:].to_numpy(dtype=float)
        if np.isnan(win).any() or np.isnan(cwin).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        c = float(cwin[-1])
        m = float(cwin.mean())
        if self.extreme == "low":
            e = float(win.min())
            gap = m - e
            num = c - e
        else:
            e = float(win.max())
            gap = e - m
            num = e - c
        if not gap > 0:
            value = 0.0
        else:
            value = max(0.0, num / gap)
            if self.cap == "one":
                value = min(1.0, value)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"extreme_level": e, "average": m, "gap": gap, "extreme": self.extreme,
                           "source": self.source, "cap": self.cap}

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
    source = params.get("source", "extreme")
    cap = params.get("cap", "one")
    closes = [float(x) for x in list(df["close"])]
    if source == "close":
        xs = closes
    elif extreme == "low":
        xs = [float(x) for x in list(df["low"])]
    else:
        xs = [float(x) for x in list(df["high"])]
    t = len(closes) - 1
    window = [xs[t - k] for k in range(lp)]
    cl = [closes[t - k] for k in range(mp)]
    for v in window + cl:
        if v != v:
            return float("nan")
    total = 0.0
    for v in cl:
        total = total + v
    mean = total / mp
    c = closes[t]
    if extreme == "low":
        level = window[0]
        for v in window:
            if v < level:
                level = v
        gap = mean - level
        dist = c - level
    else:
        level = window[0]
        for v in window:
            if v > level:
                level = v
        gap = level - mean
        dist = level - c
    if not gap > 0:
        return 0.0
    share = dist / gap
    if share < 0:
        share = 0.0
    if cap == "one" and share > 1:
        share = 1.0
    return share
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "share of the gap between the 20-day closing high and the 200-day SMA the close has fallen through (extreme=high:-1; default low side +1)"}

checks:
LowToAverageClosedShareComponent: every check passed
the bot's suite: = 1704 passed, 16 skipped, 75 deselected, 95636 warnings in 179.79s (0:02:59) ==
