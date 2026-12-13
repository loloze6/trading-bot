# BarsSinceLowBreakComponent: night20261210_c3_run | 122-01_floor-break-after-long-quiet_1d | QuietSinceLowBreakAgeComponent

## attempt 1

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 20, "max_bars": 120, "extreme": "low", "source": "high", "form": "age", "anchor": "before_run"}
reason: The wished measure is the age of the last break of a prior extreme: bars since a close broke below the prior 20 lows, counted up and capped. That is `BarsSinceHighComponent`'s measure with three differences: the low side with the `low` column as the level, the count up (min(k, max_bars) = max_bars − its output, which no config step gives), and the anchor taken before the current run of breaks. No config step gives any of these, so they are new settings whose defaults keep today's output.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `source` ("close"), `form` ("remaining"), `anchor` ("last") | A bar i breaks when close[i] > max(X[i-`lookback`] .. X[i-1]) (`extreme` "high") or close[i] < min(X[i-`lookback`] .. X[i-1]) (`extreme` "low"). X is the close (`source` "close"), or with `source` "high" the bar's extreme on the `extreme` side (the `high` column for "high", the `low` column for "low"). r = the number of consecutive breaking bars ending at t (0 when bar t does not break). The anchor i is the most recent breaking bar at or before t (`anchor` "last") or at or before t-r (`anchor` "before_run": the current run of breaks is skipped). Only bars t-`max_bars` .. t are searched. k = t − i. `form` "remaining": max(0, `max_bars` − k), and 0 when no anchor is found. `form` "age": min(k, `max_bars`), and `max_bars` when no anchor is found. With `lookback` 20, `max_bars` 120, "low", "high", "age", "before_run": min(t − i, 120), where i is the last close below the prior 20 lows before the current run of such closes | "remaining": 0 to `max_bars`. "age": 0 to `max_bars` ("last"), 1 to `max_bars` ("before_run"). Integers, never negative, no direction. "remaining" is `max_bars` on a break day and falls by one each bar. "age" grows by one for each bar since the anchor break, and with "before_run" it keeps growing through a run of breaks | regime measure | bars | `lookback` + `max_bars` + 1 (41; 141 at the wished settings) | close (bars t-`max_bars` .. t); X (bars t-`max_bars`-`lookback` .. t-1). A NaN among the values read gives NaN. These settings raise when the component is built: `lookback` < 1, `max_bars` < 1, `extreme` other than "high" or "low", `source` other than "close" or "high", `form` other than "remaining" or "age", `anchor` other than "last" or "before_run" | stateless. The defaults (`extreme` "high", `source` "close", `form` "remaining", `anchor` "last") are the original output, unchanged. A break needs a strict inequality, so a tie is not a break. "age" is `max_bars` minus "remaining"; no config step gives it, hence the setting. "before_run" reads, on a break day, how long the level held before it. The value drops to a small count on the first bar after a run of breaks. It jumps, so it belongs in regime rules. On 1d bars the wished settings give the days since the last close under its prior 20-day low, the current run of such closes excluded, capped at 120. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How long ago the close last broke its prior extreme, on every bar.

        A bar i breaks when
            extreme "high": close[i] >  max(X[i-lookback] .. X[i-1])
            extreme "low":  close[i] <  min(X[i-lookback] .. X[i-1])
        X = close (source "close"), or the bar's extreme on the `extreme` side (source "high": the `high` column for
        "high", the `low` column for "low").
        r = number of consecutive breaking bars ending at t (0 if bar t does not break).
        anchor "last":       i = most recent breaking bar in t-max_bars .. t
        anchor "before_run": i = most recent breaking bar in t-max_bars .. t-r (the current run of breaks skipped)
        k = t - i
        form "remaining" (default): max(0, max_bars - k); 0 when no anchor is found
        form "age":                 min(k, max_bars);     max_bars when no anchor is found

    The defaults (lookback 20, max_bars 20, extreme "high", source "close", form "remaining", anchor "last") are the
    original output, unchanged: max_bars on the day of a new closing high, one less each bar after, 0 once older.
    Range: integers 0 .. max_bars, never negative, no direction ("age" with "before_run": 1 .. max_bars).
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN close in bars t-max_bars .. t, or a NaN X in bars t-max_bars-lookback .. t-1, gives NaN.

    WHY THIS CANNOT LEAK: it reads the close of bars t-max_bars .. t and the X column of bars
    t-max_bars-lookback .. t-1, all at or before bar t (the last row of data).
    """

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = int(self.parameters.get("lookback", 20))
        if self.lookback < 1:
            raise ValueError(f"BarsSinceHighComponent: lookback must be >= 1, got {self.lookback}")
        self.max_bars = int(self.parameters.get("max_bars", 20))
        if self.max_bars < 1:
            raise ValueError(f"BarsSinceHighComponent: max_bars must be >= 1, got {self.max_bars}")
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"BarsSinceHighComponent: source must be 'close' or 'high', got {self.source!r}")
        self.form = self.parameters.get("form", "remaining")
        if self.form not in ("remaining", "age"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'remaining' or 'age', got {self.form!r}")
        self.anchor = self.parameters.get("anchor", "last")
        if self.anchor not in ("last", "before_run"):
            raise ValueError(f"BarsSinceHighComponent: anchor must be 'last' or 'before_run', got {self.anchor!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        L, M = self.lookback, self.max_bars
        close = data["close"].astype(float).to_numpy()
        if self.source == "close":
            lev = close
        else:
            lev = data["high" if self.extreme == "high" else "low"].astype(float).to_numpy()
        t = len(close) - 1
        if np.isnan(close[t - M:t + 1]).any() or np.isnan(lev[t - M - L:t]).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        flags = {}
        for i in range(t - M, t + 1):
            prior = lev[i - L:i]
            if self.extreme == "high":
                flags[i] = bool(close[i] > prior.max())
            else:
                flags[i] = bool(close[i] < prior.min())
        r = 0
        j = t
        while j >= t - M and flags[j]:
            r += 1
            j -= 1
        start = t if self.anchor == "last" else t - r
        k = None
        for i in range(start, t - M - 1, -1):
            if flags[i]:
                k = t - i
                break
        if self.form == "remaining":
            value = 0 if k is None else max(0, M - k)
        else:
            value = M if k is None else min(k, M)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"bars_since": k, "run": r, "extreme": self.extreme, "anchor": self.anchor}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.lookback + self.max_bars + 1
```

```python hand
def hand(df, params):
    L = int(params.get("lookback", 20))
    M = int(params.get("max_bars", 20))
    ext = params.get("extreme", "high")
    src = params.get("source", "close")
    form = params.get("form", "remaining")
    anchor = params.get("anchor", "last")
    c = [float(v) for v in list(df["close"])]
    if src == "close":
        x = c
    else:
        x = [float(v) for v in list(df["high" if ext == "high" else "low"])]
    t = len(c) - 1
    for j in range(t - M, t + 1):
        if c[j] != c[j]:
            return float("nan")
    for j in range(t - M - L, t):
        if x[j] != x[j]:
            return float("nan")
    breaks = []
    for i in range(t - M, t + 1):
        prior = x[i - L:i]
        if ext == "high":
            hit = all(c[i] > p for p in prior)
        else:
            hit = all(c[i] < p for p in prior)
        if hit:
            breaks.append(i)
    candidates = list(breaks)
    if anchor == "before_run":
        j = t
        while j in candidates:
            candidates.remove(j)
            j -= 1
    k = (t - max(candidates)) if candidates else None
    if form == "remaining":
        return 0.0 if k is None else float(max(0, M - k))
    return float(M) if k is None else float(min(k, M))
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "breakout", "method": "one rule", "why": "bars since the close last broke its prior extreme (at the wish: below the prior 20 lows, the current break run skipped), capped"}

checks:
the bot's suite fails:
un
tests/test_d146_register_read_feeds_only.py::test_registered_unread_feeds_really_put_their_columns_in_the_run
tests/test_d146_register_read_feeds_only.py::test_required_feed_missing_still_raises
tests/test_d146_register_read_feeds_only.py::test_required_feed_missing_from_an_empty_menu_still_raises
  /home/user/trading-bot/trading-bot/tests/test_d146_register_read_feeds_only.py:131: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    prints = pd.date_range(START - pd.Timedelta(days=1), periods=60, freq="8h")

tests/test_d176_sizing_block.py: 250 warnings
  /home/user/trading-bot/trading-bot/tests/test_d176_sizing_block.py:73: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    return str(pd.Timestamp("2024-04-01") + pd.Timedelta(hours=int(i)))

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_designer_v2_components.py::test_bars_since_high_bad_params_raise[params0]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
= 1 failed, 681 passed, 1 skipped, 75 deselected, 2105 warnings in 132.77s (0:02:12) =


## attempt 2

answer: built
class: BarsSinceLowBreakComponent
settings: {"period": 20, "max_bars": 120}
reason: No component counts the bars since the last close below the prior `period`-bar low, looking past the current run of such breaks. `BarsSinceLowComponent` dates the window's lowest low, not a break of a prior floor, and `BarsSinceHighComponent` counts down from a new closing high on closes. This new class computes the measure and leaves `BarsSinceHighComponent` and its checks untouched.

table: Regime measures
row: | `BarsSinceLowBreakComponent` | `period` (20), `max_bars` (120) | min(t − i, `max_bars`). A break bar is a bar j with close[j] < min(low[j-`period`] .. low[j-1]), bar j's own low excluded. r is the first bar of the run of consecutive break bars ending at t; with no run, r = t + 1. i is the most recent break bar before r. The value is `max_bars` when no such i lies in t-`max_bars`+1 .. t-1 | 1 to `max_bars`, integers, never negative; no direction. It grows by one for each further bar the floor holds and keeps growing through a run of breaks. It drops to 1 on the first non-break bar after a break | regime measure | bars | `max_bars` + `period` (140) | close (last `max_bars` rows) and low (bars t-`max_bars`-`period`+1 .. t-1; low[t] is not read). A NaN among them gives NaN. These settings raise when the component is built: `period` not an integer >= 1, `max_bars` not an integer >= 1 | stateless. A tie close = prior floor is not a break. During a run of breaks the value is the age of the quiet stretch that the run ended, plus the run's length so far. It jumps down after a run ends, so it is for regime rules, not a forecast source. A quiet stretch longer than `max_bars` reads `max_bars`. No `scaling_factor` |

```python class
class BarsSinceLowBreakComponent(SubStrategyComponent):
    """
    Bars since the last break of the floor, looking past the current run of breaks:

        break(j) = close[j] < min(low[j-period] .. low[j-1])      (bar j's own low excluded)
        r = the first bar of the run of consecutive break bars ending at t (r = t + 1 when bar t is no break)
        i = the most recent break bar before r
        raw_value = min(t - i, max_bars); max_bars when no such i lies in t-max_bars+1 .. t-1

    Range: 1 to max_bars, integers, never negative, no direction. It grows by one for each further bar the
    floor holds and keeps growing through a run of breaks. It drops to 1 on the first non-break bar after a
    break, so it is a regime measure, not a forecast source.
    Warm-up: max_bars + period rows, bar t included.
    NaN: a NaN close among the last max_bars rows, or a NaN low among bars t-max_bars-period+1 .. t-1, gives
    NaN. Building raises for a period or max_bars that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads close[t-max_bars+1 .. t] and low[t-max_bars-period+1 .. t-1], all rows up to
    and including bar t (the last row of data); no later row exists in data.
    """

    def __init__(self, name="BarsSinceLowBreak", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = self._read_int("period", 20)
        self.max_bars = self._read_int("max_bars", 120)
        self._raw_value = 0.0

    def _read_int(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool):
            raise ValueError(f"BarsSinceLowBreakComponent: {key} must be an integer >= 1, got {v!r}")
        try:
            iv = int(v)
        except (TypeError, ValueError):
            raise ValueError(f"BarsSinceLowBreakComponent: {key} must be an integer >= 1, got {v!r}")
        if iv != v or iv < 1:
            raise ValueError(f"BarsSinceLowBreakComponent: {key} must be an integer >= 1, got {v!r}")
        return iv

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()
        lo = data["low"].astype(float).to_numpy()
        t = len(c) - 1
        p = self.period
        m = self.max_bars
        if np.isnan(c[t - m + 1:t + 1]).any() or np.isnan(lo[t - m - p + 1:t]).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = m
        in_run = True
        for k in range(m):
            i = t - k
            is_break = c[i] < lo[i - p:i].min()
            if in_run:
                if is_break:
                    continue
                in_run = False
                continue
            if is_break:
                n = k
                break
        self._raw_value = float(n)
        self.confidence = 1.0
        self.debug_info = {"bars_since_break": n, "period": p, "max_bars": m}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.max_bars + self.period
```

```python hand
def hand(df, params):
    p = int(params.get("period", 20))
    m = int(params.get("max_bars", 120))
    close = [float(x) for x in list(df["close"])]
    low = [float(x) for x in list(df["low"])]
    t = len(close) - 1
    for j in range(t - m + 1, t + 1):
        if close[j] != close[j]:
            return float("nan")
    for j in range(t - m - p + 1, t):
        if low[j] != low[j]:
            return float("nan")

    def is_break(j):
        floor = low[j - p]
        for q in range(j - p, j):
            if low[q] < floor:
                floor = low[q]
        return close[j] < floor

    # first bar of the run of breaks ending at t
    r = t + 1
    while r - 1 >= t - m + 1 and is_break(r - 1):
        r = r - 1
    # most recent break before r, within the bars we may look at
    j = r - 1
    while j >= t - m + 1:
        if is_break(j):
            return float(min(t - j, m))
        j = j - 1
    return float(m)
```

classing: {"information": "price", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "breakout", "method": "one rule", "why": "bars since the last close below the prior period-bar low, looking past the current run of such breaks, capped at max_bars"}

checks:
BarsSinceLowBreakComponent: every check passed
the bot's suite: = 1831 passed, 16 skipped, 75 deselected, 97237 warnings in 500.46s (0:08:20) ==
