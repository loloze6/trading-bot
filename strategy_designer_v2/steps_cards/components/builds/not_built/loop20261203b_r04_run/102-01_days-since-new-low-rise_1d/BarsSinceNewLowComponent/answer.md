# not built: loop20261203b_r04_run | 102-01_days-since-new-low-rise_1d | BarsSinceNewLowComponent

## attempt 1

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "source": "high", "extreme": "low", "form": "count"}
reason: `BarsSinceHighComponent` already measures the age of the last new extreme, but only on closes, only for highs, and only as the countdown max(0, `max_bars` − k). The wish needs the bar's own low as the source, the low side, and the count min(k, `max_bars`), which is `max_bars` minus the countdown and which no config step gives. So the class is written again with `source`, `extreme` and `form` settings whose defaults keep today's output.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `source` ("close"), `extreme` ("high"), `form` ("countdown") | k = the bars since the last bar i (k = t − i, 0 on that bar) whose value x[i] is a new extreme against its prior `lookback` values x[i-`lookback`] .. x[i-1]. With `extreme` "high", a new extreme is x[i] > every one of them; with "low", x[i] < every one of them (strict). x is the close (`source` "close") or the bar's extreme on the `extreme` side (`source` "high": the `high` column for "high", the `low` column for "low"). k counts as `max_bars` when no such bar lies in t-`max_bars`+1 .. t. `form` "countdown": max(0, `max_bars` − k). `form` "count": min(k, `max_bars`). With `lookback` 30, "high", "low", "count": min(k, `max_bars`), k = the bars since the last low below each of its prior 30 lows | "countdown": 0 to `max_bars`, never negative, `max_bars` on the day of a new extreme, one less each bar after. "count": 0 to `max_bars`, integers, never negative, 0 on the day of a new extreme, one more each bar the extreme holds | regime measure | bars | `lookback` + `max_bars` + 1 (41; 51 at the wished settings) | close (`source` "close"), or high / low (`source` "high", by `extreme`), last `lookback` + `max_bars` + 1 rows. A NaN among them gives NaN. These settings raise when the component is built: `lookback` < 1, `max_bars` < 1, `source` other than "close" or "high", `extreme` other than "high" or "low", `form` other than "countdown" or "count" | stateless. `source` "close", `extreme` "high", `form` "countdown" (the defaults) are the original output, unchanged. "count" is `max_bars` minus "countdown"; no config step gives a constant minus a value, hence the setting. `extreme` "low" is the new-low mirror, and `negate` of the high reading is not it, hence that setting. It jumps at a new extreme (from `max_bars` to 0 with "count"), so it is for regime rules, not a forecast source. On 1d bars the wished settings give the days since the last low under the prior 30 days' lows, capped at `max_bars`. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How recent the last new extreme is, in bars:

        x[i] = close[i]                         (source "close", default)
             = high[i]  if extreme "high"       (source "high": the bar's extreme on the extreme side)
             = low[i]   if extreme "low"
        bar i is a new extreme when
             extreme "high" (default): x[i] >  max(x[i-lookback] .. x[i-1])
             extreme "low":            x[i] <  min(x[i-lookback] .. x[i-1])
        k = t - i for the most recent such bar i in t-max_bars+1 .. t (k = 0 on that bar);
            k = max_bars when none lies there
        form "countdown" (default): raw_value = max(0, max_bars - k)
        form "count":               raw_value = min(k, max_bars)

    The defaults (source "close", extreme "high", form "countdown") are the original output, unchanged:
    max_bars on the day of a new closing high, one less each bar after it, 0 once it is older than max_bars bars.
    With lookback 30, source "high", extreme "low", form "count": the bars since the last low below every one of
    its prior 30 lows, 0 on that bar, one more each bar the lows hold, capped at max_bars.
    Range: 0 to max_bars, integers, never negative. A regime measure: it jumps at a new extreme.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN in the column read, among the last lookback + max_bars + 1 rows, gives NaN.
    Building the component raises for lookback < 1, max_bars < 1, a source other than "close" or "high",
    an extreme other than "high" or "low", or a form other than "countdown" or "count".

    WHY THIS CANNOT LEAK: it reads only one column (close, high or low) of the last lookback + max_bars + 1 rows
    of data, the last row being bar t; each bar's value is known at that bar's close.
    """

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = int(self.parameters.get("lookback", 20))
        if self.lookback < 1:
            raise ValueError(f"BarsSinceHighComponent: lookback must be >= 1, got {self.lookback}")
        self.max_bars = int(self.parameters.get("max_bars", 20))
        if self.max_bars < 1:
            raise ValueError(f"BarsSinceHighComponent: max_bars must be >= 1, got {self.max_bars}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"BarsSinceHighComponent: source must be 'close' or 'high', got {self.source!r}")
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.form = self.parameters.get("form", "countdown")
        if self.form not in ("countdown", "count"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'countdown' or 'count', got {self.form!r}")
        self._raw_value = 0.0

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
            self.debug_info = {"column": col, "nan": True}
            return
        t = len(x) - 1
        k = self.max_bars
        for j in range(self.max_bars):
            i = t - j
            prior = x[i - self.lookback:i]
            if self.extreme == "high":
                hit = x[i] > prior.max()
            else:
                hit = x[i] < prior.min()
            if hit:
                k = j
                break
        if self.form == "countdown":
            value = max(0, self.max_bars - k)
        else:
            value = min(k, self.max_bars)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"column": col, "bars_since": k, "form": self.form, "extreme": self.extreme}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.lookback + self.max_bars + 1
```

```python hand
def hand(df, params):
    lookback = int(params.get("lookback", 20))
    max_bars = int(params.get("max_bars", 20))
    source = params.get("source", "close")
    extreme = params.get("extreme", "high")
    form = params.get("form", "countdown")
    if source == "close":
        vals = [float(v) for v in list(df["close"])]
    elif extreme == "high":
        vals = [float(v) for v in list(df["high"])]
    else:
        vals = [float(v) for v in list(df["low"])]
    t = len(vals) - 1
    need = lookback + max_bars + 1
    for v in vals[t - need + 1:]:
        if v != v:
            return float("nan")
    # walk back from bar t: the first bar that set a new extreme against its prior `lookback` values
    k = max_bars
    for j in range(0, max_bars):
        i = t - j
        is_new = True
        for m in range(1, lookback + 1):
            p = vals[i - m]
            if extreme == "high":
                if not vals[i] > p:
                    is_new = False
                    break
            else:
                if not vals[i] < p:
                    is_new = False
                    break
        if is_new:
            k = j
            break
    if form == "count":
        return float(k if k < max_bars else max_bars)
    d = max_bars - k
    return float(d if d > 0 else 0)
```

classing: {"information": "price", "reading": "break", "source_of_return": "by sign", "direction": 1, "signal_form": "breakout", "method": "one rule", "why": "bars since the last new extreme (here a low under its prior 30 lows), counted up and capped; rules: extreme=low,form=count:+1; extreme=high,form=countdown:+1; extreme=low,form=countdown:-1; extreme=high,form=count:-1"}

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
= 1 failed, 639 passed, 1 skipped, 75 deselected, 2106 warnings in 115.22s (0:01:55) =


## attempt 2

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "extreme": "low", "source": "high", "form": "age"}
reason: The bars since the last new extreme is already `BarsSinceHighComponent`, but only for closing highs and only as the countdown max(0, `max_bars` − k). A new low from the `low` column is the same measure on another base, and the age min(k, `max_bars`) equals `max_bars` minus the countdown, which no config step gives. So the class is written again with `extreme`, `source` and `form` settings whose defaults keep today's output. It also raises a `ValueError` for every bad setting, the check the last attempt failed.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `source` ("close"), `form` ("countdown") | k = the bars since the last bar i (k = t − i, 0 on bar t) whose value x[i] is strictly above (`extreme` "high") or strictly below (`extreme` "low") every one of its prior `lookback` values x[i-`lookback`] .. x[i-1]; k is taken as `max_bars` + 1 when no such bar lies in t-`max_bars` .. t. x is the close (`source` "close") or the bar's extreme on the `extreme` side (`source` "high": the `high` column for "high", the `low` column for "low"). `form` "countdown": max(0, `max_bars` − k). `form` "age": min(k, `max_bars`) | "countdown": 0 to `max_bars`, never negative; `max_bars` on the day of a new extreme, one less each bar after it, 0 once it is `max_bars` bars old or older. "age": 0 to `max_bars`, never negative; 0 on the day of a new extreme, growing by one each bar the extreme holds, `max_bars` once it is `max_bars` bars old or older; no sign | regime measure | bars | `lookback` + `max_bars` + 1 (41; 51 at the wished settings) | close (`source` "close"), or high / low (`source` "high", the `extreme` side), over the last `lookback` + `max_bars` + 1 rows. A NaN among them gives NaN. These settings raise when the component is built: `lookback` or `max_bars` not an integer >= 1, `extreme` other than "high" or "low", `source` other than "close" or "high", `form` other than "countdown" or "age" | stateless. `extreme` "high", `source` "close", `form` "countdown" (the defaults) are the original output, unchanged. A new extreme needs a strict break, so a tie is not one. "age" is `max_bars` minus "countdown", which no config step gives, hence the setting. `extreme` "low" with `source` "high" reads the `low` column: on 1d bars the wished settings give the days since the last new 30-day low, up to 20. Both forms jump at a new extreme (to 0 or to `max_bars`), so they are for regime rules, not a forecast source. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    Bars since the last new extreme, on every bar:

        x[i] = close[i]                          (source "close", default)
             = high[i]  (extreme "high") or low[i] (extreme "low")   (source "high")
        a bar i is a new extreme when
            extreme "high" (default): x[i] >  max(x[i-lookback] .. x[i-1])
            extreme "low":            x[i] <  min(x[i-lookback] .. x[i-1])
        k = t - i for the most recent such bar i in t-max_bars .. t (k = 0 on bar t);
            k = max_bars + 1 when none lies there
        form "countdown" (default): raw_value = max(0, max_bars - k)
        form "age":                 raw_value = min(k, max_bars)

    Range: 0 to max_bars, never negative, no sign. "countdown" is max_bars on the day of a new extreme and falls
    by one each bar; "age" is 0 on that day and grows by one each bar the extreme holds.
    The defaults (extreme "high", source "close", form "countdown") are the original output, unchanged.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN in the column read, among the last lookback + max_bars + 1 rows, gives NaN.

    WHY THIS CANNOT LEAK: it reads only one column (close, high or low) of the last lookback + max_bars + 1 rows
    of data, the last of which is bar t; each comparison uses bars at or before the bar compared.

    Building the component raises ValueError for a lookback or max_bars that is not an integer >= 1, an extreme
    other than "high" or "low", a source other than "close" or "high", or a form other than "countdown" or "age".
    """

    @staticmethod
    def _as_int(name, value, low):
        if isinstance(value, bool) or value is None:
            raise ValueError(f"BarsSinceHighComponent: {name} must be an integer >= {low}, got {value!r}")
        try:
            f = float(value)
        except (TypeError, ValueError):
            raise ValueError(f"BarsSinceHighComponent: {name} must be an integer >= {low}, got {value!r}")
        if f != f or f in (float("inf"), float("-inf")) or f != int(f) or int(f) < low:
            raise ValueError(f"BarsSinceHighComponent: {name} must be an integer >= {low}, got {value!r}")
        return int(f)

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = self._as_int("lookback", self.parameters.get("lookback", 20), 1)
        self.max_bars = self._as_int("max_bars", self.parameters.get("max_bars", 20), 1)
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"BarsSinceHighComponent: source must be 'close' or 'high', got {self.source!r}")
        self.form = self.parameters.get("form", "countdown")
        if self.form not in ("countdown", "age"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'countdown' or 'age', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.lookback
        m = self.max_bars
        col = "close" if self.source == "close" else self.extreme
        x = data[col].astype(float).to_numpy()[-(n + m + 1):]
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = len(x) - 1
        k = m + 1
        for j in range(0, m + 1):
            i = t - j
            prior = x[i - n:i]
            if self.extreme == "high":
                hit = x[i] > prior.max()
            else:
                hit = x[i] < prior.min()
            if hit:
                k = j
                break
        if self.form == "countdown":
            self._raw_value = float(max(0, m - k))
        else:
            self._raw_value = float(min(k, m))
        self.confidence = 1.0
        self.debug_info = {"bars_since": k, "column": col, "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.lookback + self.max_bars + 1
```

```python hand
def hand(df, params):
    n = int(params.get("lookback", 20))
    m = int(params.get("max_bars", 20))
    extreme = params.get("extreme", "high")
    source = params.get("source", "close")
    form = params.get("form", "countdown")
    if source == "close":
        col = "close"
    else:
        col = extreme
    x = [float(v) for v in list(df[col])]
    t = len(x) - 1
    # rows read: t-m-n .. t
    for idx in range(t - m - n, t + 1):
        if x[idx] != x[idx]:
            return float("nan")
    k = m + 1
    j = 0
    while j <= m:
        i = t - j
        is_new = True
        for p in range(i - n, i):
            if extreme == "high":
                if not x[i] > x[p]:
                    is_new = False
                    break
            else:
                if not x[i] < x[p]:
                    is_new = False
                    break
        if is_new:
            k = j
            break
        j = j + 1
    if form == "countdown":
        value = m - k
        if value < 0:
            value = 0
        return float(value)
    if k > m:
        return float(m)
    return float(k)
```

classing: {"information": "price", "reading": "break", "source_of_return": "by sign", "direction": 1, "signal_form": "breakout", "method": "one rule", "why": "bars since the last bar that broke beyond its prior lookback extreme (close or high/low), as a countdown from the break or as its age; rule: extreme=high,form=countdown:+1; extreme=low,form=countdown:-1; extreme=low,form=age:+1; extreme=high,form=age:-1"}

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
= 1 failed, 639 passed, 1 skipped, 75 deselected, 2106 warnings in 111.75s (0:01:51) =


## attempt 3

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "max_bars": 20, "extreme": "low", "source": "high", "form": "age"}
reason: The catalogue has one measure of the age of the last closing record, `BarsSinceHighComponent`. It counts only new closing highs and outputs a countdown, max(0, `max_bars` − k). The days since the last new 30-bar low of the `low` column are the same measure with three new settings. `extreme` picks the low record, `source` reads the bar's low, and `form` "age" gives min(k, `max_bars`), which is `max_bars` minus the countdown; no config step gives that. The defaults keep today's output, and the settings are now checked strictly, so every value that made no sense before still raises.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `source` ("close"), `form` ("countdown") | k = the bars since the last record bar i (k = 0 when bar t is one), searched over i = t .. t-`max_bars`, and k = `max_bars` + 1 when none is found. A record bar is X[i] > max(X[i-`lookback`] .. X[i-1]) with `extreme` "high", or X[i] < min(X[i-`lookback`] .. X[i-1]) with `extreme` "low". X is the close (`source` "close") or the bar's extreme on the `extreme` side (`source` "high": the `high` column for "high", the `low` column for "low"). `form` "countdown": max(0, `max_bars` − k). `form` "age": min(k, `max_bars`). At the wished settings: the days since the last bar whose low was below every one of its prior 30 lows, capped at 20 | 0 to `max_bars`, integers, never negative; no direction. "countdown": `max_bars` on a record bar, one less each bar after it, 0 once the record is `max_bars` or more bars old. "age": 0 on a record bar, one more each bar the record holds, `max_bars` once it is that old | regime measure | bars | `lookback` + `max_bars` + 1 (41; 51 at the wished settings) | X over the last `lookback` + `max_bars` + 1 rows (close, high or low). A NaN among them gives NaN. These settings raise when the component is built: `lookback` or `max_bars` not an integer >= 1 (bools, strings and fractional values included), `extreme` other than "high" or "low", `source` other than "close" or "high", `form` other than "countdown" or "age" | stateless. The defaults (`extreme` "high", `source` "close", `form` "countdown") are the original output, unchanged. `extreme` "low" times the last new low; `negate` of the high age is not it, hence the setting. "age" is `max_bars` minus "countdown", and no config step gives that, hence the setting. A record needs a strictly higher (or lower) value; a tie is not a record. Either form jumps on a record bar (age to 0, countdown to `max_bars`), so it belongs in regime rules, not as a forecast source. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How recent the last record (a new high or a new low) is, in bars.

        X = close (source "close", default), or the bar's extreme on the extreme side
            (source "high": the `high` column for extreme "high", the `low` column for extreme "low")
        record at bar i:  extreme "high" (default): X[i] > max(X[i-lookback] .. X[i-1])
                          extreme "low":            X[i] < min(X[i-lookback] .. X[i-1])
        k = t - i for the most recent record bar i in t-max_bars .. t (k = 0 on a record bar);
            k = max_bars + 1 when none is found
        form "countdown" (default): raw_value = max(0, max_bars - k)
        form "age":                 raw_value = min(k, max_bars)

    The defaults (extreme "high", source "close", form "countdown") are the original output, unchanged.
    With lookback 30, extreme "low", source "high" and form "age", the output is the number of bars since the
    last bar whose low was below every one of its prior 30 lows, capped at max_bars.
    Range: 0 to max_bars, integers, never negative; no direction. It is a regime measure and jumps on a record bar.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN among the last lookback + max_bars + 1 values of X gives NaN.
    Building the component raises for a lookback or max_bars that is not an integer >= 1 (bools, strings and
    fractional values included), an extreme other than "high" or "low", a source other than "close" or "high",
    or a form other than "countdown" or "age".

    WHY THIS CANNOT LEAK: it reads only the rows up to and including bar t (the last row of data), the last
    lookback + max_bars + 1 values of one column (close, high or low), each known at its bar's close.
    """

    def __init__(self, name="Bars since high", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = self._int_param("lookback", 20)
        self.max_bars = self._int_param("max_bars", 20)
        self.extreme = self.parameters.get("extreme", "high")
        if not isinstance(self.extreme, str) or self.extreme not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.source = self.parameters.get("source", "close")
        if not isinstance(self.source, str) or self.source not in ("close", "high"):
            raise ValueError(f"BarsSinceHighComponent: source must be 'close' or 'high', got {self.source!r}")
        self.form = self.parameters.get("form", "countdown")
        if not isinstance(self.form, str) or self.form not in ("countdown", "age"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'countdown' or 'age', got {self.form!r}")
        self._raw_value = 0.0

    def _int_param(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool) or not isinstance(v, (int, float, np.integer, np.floating)):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        fv = float(v)
        if fv != fv or fv != int(fv) or int(fv) < 1:
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        return int(fv)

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
            self.debug_info = {"column": col, "k": None}
            return
        t = len(x) - 1
        k = self.max_bars + 1
        for d in range(0, self.max_bars + 1):
            i = t - d
            prior = x[i - self.lookback:i]
            if self.extreme == "high":
                is_record = x[i] > prior.max()
            else:
                is_record = x[i] < prior.min()
            if is_record:
                k = d
                break
        if self.form == "age":
            self._raw_value = float(min(k, self.max_bars))
        else:
            self._raw_value = float(max(0, self.max_bars - k))
        self.confidence = 1.0
        self.debug_info = {"column": col, "k": k, "extreme": self.extreme, "form": self.form}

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
    form = params.get("form", "countdown")
    if source == "close":
        values = [float(v) for v in list(df["close"])]
    elif extreme == "high":
        values = [float(v) for v in list(df["high"])]
    else:
        values = [float(v) for v in list(df["low"])]
    t = len(values) - 1
    first = t - max_bars - lookback
    for j in range(first, t + 1):
        if values[j] != values[j]:
            return float("nan")
    age = None
    back = 0
    while back <= max_bars:
        i = t - back
        record = True
        for j in range(i - lookback, i):
            if extreme == "high":
                if not values[i] > values[j]:
                    record = False
                    break
            else:
                if not values[i] < values[j]:
                    record = False
                    break
        if record:
            age = back
            break
        back += 1
    if age is None:
        age = max_bars + 1
    if form == "age":
        return float(age if age < max_bars else max_bars)
    left = max_bars - age
    return float(left if left > 0 else 0)
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "breakout", "method": "one rule", "why": "the bars since the last bar whose low broke below every one of its prior 30 lows, capped at max_bars (extreme=low, form=age)"}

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
= 1 failed, 639 passed, 1 skipped, 75 deselected, 2106 warnings in 112.80s (0:01:52) =

