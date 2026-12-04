# not built: loop20261203b_r09_run | 102-01_days-since-new-low-rise_1d | BarsSinceNewLowComponent

## attempt 1

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "max_bars": 20, "extreme": "low", "source": "high", "form": "age"}
reason: `BarsSinceHighComponent` already measures the time since a new extreme, but only for new closing highs, and it outputs the recency `max(0, max_bars − k)`. The wish needs three things it lacks: a new low rather than a new high, read on the `low` column rather than the close, and the age `min(k, max_bars)`, which is `max_bars` minus today's output and which no config step gives. So the whole class is rewritten with `extreme`, `source` and `form` settings, and their defaults keep today's output exactly.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `source` ("close"), `form` ("recency") | k = the number of bars since the most recent bar i in t-`max_bars` .. t that sets a new extreme (k = 0 when that bar is t). X is the close (`source` "close"), or the bar's extreme on the `extreme` side (`source` "high": the `high` column for "high", the `low` column for "low"). `extreme` "high": bar i sets one when X[i] > max(X[i-`lookback`] .. X[i-1]). `extreme` "low": bar i sets one when X[i] < min(X[i-`lookback`] .. X[i-1]). k = `max_bars` + 1 when no such bar exists in that range. `form` "recency": max(0, `max_bars` − k). `form` "age": min(k, `max_bars`). With `lookback` 30, "low", "high", "age": the bars since the last low strictly below its 30 prior lows, capped at `max_bars` | "recency": 0 to `max_bars`, never negative, no direction; `max_bars` on the bar of a new extreme, one less each bar after it, 0 once it is older than `max_bars` bars. "age": 0 to `max_bars`, never negative, no direction; 0 on the bar of a new extreme, one more each bar it holds, `max_bars` once none is that recent | regime measure | bars | `lookback` + `max_bars` + 1 (41; 51 at the wished settings) | close (`source` "close"), or high / low (`source` "high", per `extreme`), over the last `lookback` + `max_bars` + 1 rows. A NaN in any of them gives NaN. These settings raise when the component is built: `lookback` < 1, `max_bars` < 1, `extreme` other than "high" or "low", `source` other than "close" or "high", `form` other than "recency" or "age" | stateless. `extreme` "high", `source` "close" and `form` "recency" (the defaults) are the original output, unchanged. "low" counts new lows, which no config step gives from the high reading, hence the setting. `source` "high" reads the bar's intraday extreme, as in `DistanceFromHighComponent`. "age" is `max_bars` minus "recency"; no config step adds a constant, hence the setting. A new extreme must be strict, so a tie is not one. It jumps to 0 ("age") or to `max_bars` ("recency") on the bar of a new extreme, so it is for regime rules, not a forecast source. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    Time since the last new extreme, on every bar.

        X = close (source "close", default), or the bar's extreme on the `extreme` side
            (source "high": the `high` column for extreme "high", the `low` column for extreme "low")
        new extreme at bar i:
            extreme "high" (default): X[i] >  max(X[i-lookback] .. X[i-1])
            extreme "low":            X[i] <  min(X[i-lookback] .. X[i-1])
        k = t - i for the most recent such i in t-max_bars .. t; k = max_bars + 1 if there is none
        form "recency" (default): raw_value = max(0, max_bars - k)
        form "age":               raw_value = min(k, max_bars)

    The defaults (extreme "high", source "close", form "recency") give the original output, unchanged: max_bars
    on the bar of a new closing high, one less each bar after it, and 0 once it is older than max_bars bars.
    With lookback 30, extreme "low", source "high" and form "age", the output is the number of bars since the last
    low strictly below each of its 30 prior lows: 0 on that bar, rising by one each bar the low holds, and capped
    at max_bars.
    Range: 0 to max_bars, integers, never negative, no direction. It is a regime measure: it jumps on the bar of a
    new extreme.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN in the X values of the last lookback + max_bars + 1 rows gives NaN.

    WHY THIS CANNOT LEAK: it reads only the close (or the high or low) of the last lookback + max_bars + 1 rows of
    data, the last being bar t. Every comparison sets a bar against bars before it.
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
        self.form = self.parameters.get("form", "recency")
        if self.form not in ("recency", "age"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'recency' or 'age', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if self.source == "close":
            col = "close"
        else:
            col = "high" if self.extreme == "high" else "low"
        need = self.get_required_periods()
        x = data[col].astype(float).to_numpy()[-need:]
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {"column": col, "k": None}
            return
        t = len(x) - 1
        k = self.max_bars + 1
        for back in range(self.max_bars + 1):
            i = t - back
            prior = x[i - self.lookback:i]
            if self.extreme == "high":
                hit = x[i] > prior.max()
            else:
                hit = x[i] < prior.min()
            if hit:
                k = back
                break
        if self.form == "age":
            self._raw_value = float(min(k, self.max_bars))
        else:
            self._raw_value = float(max(0, self.max_bars - k))
        self.confidence = 1.0
        self.debug_info = {"column": col, "k": k, "extreme": self.extreme, "form": self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.lookback + self.max_bars + 1
```

```python hand
def hand(df, params):
    lookback = int(params.get("lookback", 20))
    max_bars = int(params.get("max_bars", 20))
    extreme = params.get("extreme", "high")
    source = params.get("source", "close")
    form = params.get("form", "recency")
    if source == "close":
        xs = [float(v) for v in list(df["close"])]
    elif extreme == "high":
        xs = [float(v) for v in list(df["high"])]
    else:
        xs = [float(v) for v in list(df["low"])]
    t = len(xs) - 1
    first = t - max_bars - lookback
    for j in range(first, t + 1):
        if xs[j] != xs[j]:
            return float("nan")
    k = None
    i = t
    while i >= t - max_bars:
        ok = True
        for j in range(i - lookback, i):
            if extreme == "high":
                if not xs[i] > xs[j]:
                    ok = False
            else:
                if not xs[i] < xs[j]:
                    ok = False
        if ok:
            k = t - i
            break
        i -= 1
    if k is None:
        k = max_bars + 1
    if form == "age":
        return float(k if k < max_bars else max_bars)
    r = max_bars - k
    return float(r if r > 0 else 0)
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "breakout", "method": "one rule", "why": "bars since the last bar that set a new extreme against its prior lookback bars (at the wish: a new low on the low column), as an age capped at max_bars (form=age) or a recency max_bars minus it (form=recency)"}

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
= 1 failed, 644 passed, 1 skipped, 75 deselected, 2106 warnings in 134.43s (0:02:14) =


## attempt 2

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "extreme": "low", "source": "high_low", "form": "age"}
reason: `BarsSinceHighComponent` already measures how recent the last new extreme is, but only for closing highs and only as the countdown max(0, `max_bars` − k). No config step turns that countdown into the count k (`negate` gives k − `max_bars`). The wish needs three new settings on the same measure: `extreme` "low" for new lows, `source` "high_low" to read the `low` column, and `form` "age" for min(k, `max_bars`). Their defaults keep today's output. The class is written again with every setting checked when it is built, so an impossible setting such as a `lookback` or `max_bars` below 1, or a non-integer one, raises `ValueError`.
table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `source` ("close"), `form` ("recency") | X is the close (`source` "close"), or with `source` "high_low" the bar's extreme on the `extreme` side (the `high` column for "high", the `low` column for "low"). A new extreme at bar i means X[i] > max(X[i-`lookback`] .. X[i-1]) for "high", or X[i] < min(X[i-`lookback`] .. X[i-1]) for "low" (strict, so a tie is not one). k = t − i for the most recent such i in t-`max_bars` .. t; there is no k when none is found. `form` "recency": max(0, `max_bars` − k), and 0 when there is no k. `form` "age": min(k, `max_bars`), and `max_bars` when there is no k. With `lookback` 30, "low", "high_low", "age": the bars since the last low strictly below its prior 30 lows, capped at `max_bars` | 0 to `max_bars`, integers, never negative; no direction. "recency" is `max_bars` on the bar of a new extreme and falls by one each bar after it. "age" is 0 on that bar and rises by one each bar without a new extreme, holding at `max_bars` | regime measure | bars | `lookback` + `max_bars` + 1 (41) | the `close` column, or `high` / `low` with "high_low" (last `lookback` + `max_bars` + 1 rows). A NaN among them gives NaN. These settings raise when the component is built: `lookback` or `max_bars` not an integer >= 1, `extreme` other than "high" or "low", `source` other than "close" or "high_low", `form` other than "recency" or "age" | stateless. `extreme` "high", `source` "close", `form` "recency" (the defaults) are the original output, unchanged. "low" counts from new lows. "high_low" reads the bar's extreme instead of the close. "age" is the count itself, which no config step gives (`negate` of "recency" is "age" − `max_bars` only before the cap). It jumps at a new extreme (to 0 with "age"), so it is for regime rules, not a forecast source. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How recent the last new extreme is, in bars.

        X = close (source "close", default), or with source "high_low" the bar's extreme on the
            `extreme` side: the `high` column for "high", the `low` column for "low".
        bar i is a new extreme when
            extreme "high" (default): X[i] >  max(X[i-lookback] .. X[i-1])   (strict, a tie is not one)
            extreme "low":            X[i] <  min(X[i-lookback] .. X[i-1])   (strict)
        k = t - i for the most recent new extreme i in t-max_bars .. t (none found: no k)
        form "recency" (default): raw_value = max(0, max_bars - k), 0 with no k
        form "age":               raw_value = min(k, max_bars),     max_bars with no k

    The defaults (lookback 20, max_bars 20, extreme "high", source "close", form "recency") give the original
    output, unchanged. With lookback 30, extreme "low", source "high_low" and form "age" the value is the number
    of bars since the last low strictly below its prior 30 lows, capped at max_bars: 0 on a new low, rising by
    one each bar without one.
    Range: integers 0 .. max_bars, never negative, no direction. It jumps at a new extreme: it is a regime
    measure, not a forecast source.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN in the column read, among the last lookback + max_bars + 1 rows, gives NaN.
    Building raises ValueError for a lookback or max_bars that is not an integer >= 1, an extreme other than
    "high" or "low", a source other than "close" or "high_low", or a form other than "recency" or "age".

    WHY THIS CANNOT LEAK: it reads only the close (or the high / low) of the last lookback + max_bars + 1 rows of
    data, ending at bar t (the last row); each bar i is compared only with the lookback rows before it.
    """

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = self._int_setting("lookback", 20)
        self.max_bars = self._int_setting("max_bars", 20)
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high_low"):
            raise ValueError(f"BarsSinceHighComponent: source must be 'close' or 'high_low', got {self.source!r}")
        self.form = self.parameters.get("form", "recency")
        if self.form not in ("recency", "age"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'recency' or 'age', got {self.form!r}")
        self._raw_value = 0.0

    def _int_setting(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool) or not isinstance(v, (int, float, np.integer, np.floating)):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        if not np.isfinite(float(v)) or int(v) != v or int(v) < 1:
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        return int(v)

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        if self.source == "close":
            col = "close"
        else:
            col = "high" if self.extreme == "high" else "low"
        x = data[col].astype(float).to_numpy()[-n:]
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = n - 1
        k = None
        for i in range(t, t - self.max_bars - 1, -1):
            prior = x[i - self.lookback:i]
            if self.extreme == "high":
                is_new = x[i] > prior.max()
            else:
                is_new = x[i] < prior.min()
            if is_new:
                k = t - i
                break
        if self.form == "recency":
            value = 0 if k is None else max(0, self.max_bars - k)
        else:
            value = self.max_bars if k is None else min(k, self.max_bars)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"bars_since_extreme": k, "column": col, "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.lookback + self.max_bars + 1
```

```python hand
def hand(df, params):
    lookback = int(params.get("lookback", 20))
    max_bars = int(params.get("max_bars", 20))
    extreme = params.get("extreme", "high")
    source = params.get("source", "close")
    form = params.get("form", "recency")
    if source == "close":
        col = "close"
    elif extreme == "high":
        col = "high"
    else:
        col = "low"
    vals = [float(v) for v in list(df[col])]
    need = lookback + max_bars + 1
    vals = vals[len(vals) - need:]
    for v in vals:
        if v != v:
            return float("nan")
    t = len(vals) - 1
    k = None
    i = t
    while i >= t - max_bars:
        is_new = True
        for j in range(i - lookback, i):
            if extreme == "high":
                if not vals[i] > vals[j]:
                    is_new = False
                    break
            else:
                if not vals[i] < vals[j]:
                    is_new = False
                    break
        if is_new:
            k = t - i
            break
        i = i - 1
    if form == "recency":
        if k is None:
            return 0.0
        return float(max(0, max_bars - k))
    if k is None:
        return float(max_bars)
    return float(min(k, max_bars))
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "breakout", "method": "one rule", "why": "bars since the last low strictly below its prior 30 lows, capped at max_bars: how long the low has held"}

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
= 1 failed, 644 passed, 1 skipped, 75 deselected, 2106 warnings in 132.02s (0:02:12) =


## attempt 3

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "max_bars": 30, "extreme": "low", "source": "high", "form": "age"}
reason: `BarsSinceHighComponent` already measures the time since a bar set a new extreme over its prior `lookback` bars, but only for closing highs, and only in the falling "recency" form (`max_bars` − k). Three new settings give the wished bars since a new low of the `low` column, counted up from 0. No config step gives the low side (`negate` is not it) or the rising count (no step adds a constant). The defaults keep today's output, and the original parameter checks are kept: the earlier failure was a bad-parameter test.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `source` ("close"), `form` ("recency") | k = the bars since the last bar i in t-`max_bars` .. t (k = t − i; k = `max_bars` + 1 when there is none) whose value X[i] sets a new extreme over its prior `lookback` bars. With `extreme` "high", X[i] > max(X[i-`lookback`] .. X[i-1]). With `extreme` "low", X[i] < min(X[i-`lookback`] .. X[i-1]). In both cases the comparison is strict. X is the close (`source` "close") or the bar's extreme on the `extreme` side (`source` "high": the `high` column for "high", the `low` column for "low"). `form` "recency": max(0, `max_bars` − k). `form` "age": min(k, `max_bars`). At the wished settings: the bars since the last low below every one of its prior 30 lows, capped at 30 | "recency": 0 to `max_bars`, integers, never negative; `max_bars` on the bar of a new extreme, one less each bar after it, 0 once the extreme is `max_bars` bars old or more. "age": 0 to `max_bars`, integers, never negative; 0 on the bar of a new extreme, rising by one each bar without one, `max_bars` once it is that old or older. No direction | regime measure | bars | `lookback` + `max_bars` + 1 (41; 61 at the wished settings) | closes (`source` "close"), or high (`extreme` "high") or low (`extreme` "low") with `source` "high", over the last `lookback` + `max_bars` + 1 rows. A NaN in those rows gives NaN. These settings raise when the component is built: `lookback` or `max_bars` not an integer >= 1, `extreme` other than "high" or "low", `source` other than "close" or "high", `form` other than "recency" or "age" | stateless. `extreme` "high", `source` "close" and `form` "recency" (the defaults) give the original output, unchanged. "low" counts from the last new low; `negate` is not it, hence the setting. "age" is `max_bars` minus "recency" for k <= `max_bars`; no config step adds a constant, hence the setting. The value jumps at a new extreme (to 0 with "age"), so it belongs in regime rules, not as a forecast source. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How long ago the last new extreme was set, on every bar.

        X[i] = close[i]                          (source "close", default)
             = high[i] (extreme "high") or low[i] (extreme "low")   (source "high")
        bar i is a new extreme when
            extreme "high" (default): X[i] >  max(X[i-lookback] .. X[i-1])
            extreme "low":            X[i] <  min(X[i-lookback] .. X[i-1])
        k = t - i for the most recent such i in t-max_bars .. t; k = max_bars + 1 if there is none
        form "recency" (default): raw_value = max(0, max_bars - k)
        form "age":               raw_value = min(k, max_bars)

    The defaults (lookback 20, max_bars 20, extreme "high", source "close", form "recency") give the original
    output, unchanged. With lookback 30, max_bars 30, extreme "low", source "high" and form "age" the value is the
    number of bars since the last low strictly below every one of its prior 30 lows, capped at 30.
    Range: integers 0 to max_bars, never negative, no direction. "recency" is max_bars on the bar of a new extreme
    and falls by one each bar. "age" is 0 there and rises by one each bar.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN in the rows read (the last lookback + max_bars + 1 values of X) gives NaN.

    WHY THIS CANNOT LEAK: it reads only the close, high or low column of the last lookback + max_bars + 1 rows of
    data, which end at bar t (the last row). Each new-extreme test at bar i reads bars i-lookback .. i <= t.

    Building the component raises ValueError for a lookback or max_bars that is not an integer >= 1, an extreme
    other than "high" or "low", a source other than "close" or "high", or a form other than "recency" or "age".
    """

    @staticmethod
    def _int_setting(params, key, default, minimum):
        v = params.get(key, default)
        if isinstance(v, bool):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= {minimum}, got {v!r}")
        try:
            iv = int(v)
        except (TypeError, ValueError):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= {minimum}, got {v!r}")
        try:
            if iv != v:
                raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= {minimum}, got {v!r}")
        except TypeError:
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= {minimum}, got {v!r}")
        if iv < minimum:
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= {minimum}, got {v!r}")
        return iv

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = self._int_setting(self.parameters, "lookback", 20, 1)
        self.max_bars = self._int_setting(self.parameters, "max_bars", 20, 1)
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"BarsSinceHighComponent: source must be 'close' or 'high', got {self.source!r}")
        self.form = self.parameters.get("form", "recency")
        if self.form not in ("recency", "age"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'recency' or 'age', got {self.form!r}")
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
        need = self.get_required_periods()
        x = data[col].astype(float).to_numpy()[-need:]
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'k': float("nan")}
            return
        t = len(x) - 1
        k = self.max_bars + 1
        for i in range(t, t - self.max_bars - 1, -1):
            prior = x[i - self.lookback:i]
            if self.extreme == "high":
                is_new = x[i] > prior.max()
            else:
                is_new = x[i] < prior.min()
            if is_new:
                k = t - i
                break
        if self.form == "recency":
            value = max(0, self.max_bars - k)
        else:
            value = min(k, self.max_bars)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'k': k, 'extreme': self.extreme, 'source': self.source, 'form': self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.lookback + self.max_bars + 1
```

```python hand
def hand(df, params):
    lookback = int(params.get("lookback", 20))
    max_bars = int(params.get("max_bars", 20))
    extreme = params.get("extreme", "high")
    source = params.get("source", "close")
    form = params.get("form", "recency")
    if source == "close":
        values = [float(v) for v in list(df["close"])]
    elif extreme == "high":
        values = [float(v) for v in list(df["high"])]
    else:
        values = [float(v) for v in list(df["low"])]
    t = len(values) - 1
    # rows read: t-max_bars-lookback .. t
    first = t - max_bars - lookback
    for j in range(first, t + 1):
        if values[j] != values[j]:
            return float("nan")
    k = None
    age = 0
    i = t
    while age <= max_bars:
        broke = True
        for j in range(i - lookback, i):
            if extreme == "high":
                if not values[i] > values[j]:
                    broke = False
            else:
                if not values[i] < values[j]:
                    broke = False
        if broke:
            k = age
            break
        age += 1
        i -= 1
    if k is None:
        k = max_bars + 1
    if form == "recency":
        out = max_bars - k
        if out < 0:
            out = 0
        return float(out)
    if k > max_bars:
        return float(max_bars)
    return float(k)
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "breakout", "method": "one rule", "why": "the bars since the last new extreme (a high, or with extreme=low a low) over its prior lookback bars, counted down from max_bars (recency) or up from 0 (age), capped at max_bars"}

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
= 1 failed, 644 passed, 1 skipped, 75 deselected, 2106 warnings in 135.56s (0:02:15) =

