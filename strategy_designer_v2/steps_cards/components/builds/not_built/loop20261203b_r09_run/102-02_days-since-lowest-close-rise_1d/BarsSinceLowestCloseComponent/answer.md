# not built: loop20261203b_r09_run | 102-02_days-since-lowest-close-rise_1d | BarsSinceLowestCloseComponent

## attempt 1

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "max_bars": 20, "extreme": "low", "form": "age"}
reason: `BarsSinceHighComponent` already measures the time since a closing extreme against its prior `lookback` closes. It reads only new highs, though, and outputs `max_bars` − k. No config step gives the low-side extreme or min(k, `max_bars`), because `negate` does not add `max_bars` back. So the class is written again with two settings, `extreme` and `form`. Their defaults ("high", "recency") keep today's output exactly.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `form` ("recency") | k = the bars since the last bar i (bar t included, k = 0 on it) that set a closing extreme against its prior `lookback` closes (close[i-`lookback`] .. close[i-1]). With `extreme` "high" that means close[i] > every one of them. With `extreme` "low" it means close[i] <= every one of them. `form` "recency": max(0, `max_bars` − k), and 0 when no such bar is in i = t-`max_bars` .. t. `form` "age": min(k, `max_bars`), and `max_bars` when no such bar is in that span. With `lookback` 30, `extreme` "low", "age": the bars since the last close at or below every prior 30 closes, capped at 20 | 0 to `max_bars`, integers, never negative; no sign of its own. "recency" is `max_bars` on the extreme bar and one less each bar after it. "age" is 0 on the extreme bar and grows by one each bar the extreme holds | regime measure | bars | `lookback` + `max_bars` + 1 (41; 51 at the wished settings) | closes only (last `lookback` + `max_bars` + 1 rows). A NaN close among them gives NaN. These settings raise when the component is built: `lookback` < 1, `max_bars` < 1, `extreme` other than "high" or "low", `form` other than "recency" or "age" | stateless. `extreme` "high" with `form` "recency" (the defaults) is the original output, unchanged. A new high needs a strictly higher close. A new low counts ties (at or below), as the wish defines it. "age" is `max_bars` minus "recency", which no config step gives (`negate` does not add `max_bars`), hence the setting. Both forms jump at a new extreme ("age" resets from up to `max_bars` to 0), so the component is for regime rules, not a forecast source. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How recent the last closing extreme is, on bar t (closes only):

        A bar i sets an extreme when, against its prior `lookback` closes close[i-lookback] .. close[i-1]:
            extreme = "high" (default): close[i] >  max(prior)   (strictly higher; a tie is not a new high)
            extreme = "low":            close[i] <= min(prior)   (at or below; a tie counts)
        k = t - i for the most recent such bar i in t-max_bars .. t (k = 0 when bar t itself sets it).
        form = "recency" (default): max(0, max_bars - k); 0 when no such bar lies in t-max_bars .. t
        form = "age":               min(k, max_bars);     max_bars when no such bar lies in t-max_bars .. t

    The defaults (extreme "high", form "recency") give the original output, unchanged.
    Range: 0 to max_bars, integers, never negative, no sign of its own. "recency" is max_bars on the extreme bar
    and falls by one each bar after it. "age" is 0 on the extreme bar and grows by one each bar the extreme holds.
    Both jump at a new extreme, so this is a regime measure.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN close among the last lookback + max_bars + 1 rows gives NaN.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last lookback + max_bars + 1 rows of data,
    the last row being bar t; no row after bar t exists in what it is given.

    Building raises for lookback < 1, max_bars < 1, an extreme other than "high" or "low", or a form other
    than "recency" or "age".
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
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = n - 1
        found = None
        for k in range(self.max_bars + 1):
            i = t - k
            prior = c[i - self.lookback:i]
            if self.extreme == "high":
                hit = c[i] > prior.max()
            else:
                hit = c[i] <= prior.min()
            if hit:
                found = k
                break
        if self.form == "recency":
            value = 0 if found is None else max(0, self.max_bars - found)
        else:
            value = self.max_bars if found is None else min(found, self.max_bars)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'bars_since': found, 'extreme': self.extreme, 'form': self.form}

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
    form = params.get("form", "recency")
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    # rows read: t - lookback - max_bars .. t
    for j in range(t - lookback - max_bars, t + 1):
        if closes[j] != closes[j]:
            return float("nan")
    since = None
    i = t
    while i >= t - max_bars:
        is_extreme = True
        for p in range(i - lookback, i):
            if extreme == "high":
                if not closes[i] > closes[p]:
                    is_extreme = False
                    break
            else:
                if not closes[i] <= closes[p]:
                    is_extreme = False
                    break
        if is_extreme:
            since = t - i
            break
        i = i - 1
    if form == "age":
        if since is None:
            return float(max_bars)
        return float(since if since < max_bars else max_bars)
    if since is None:
        return 0.0
    v = max_bars - since
    return float(v if v > 0 else 0)
```

classing: {"information": "price", "reading": "break", "source_of_return": "by sign", "direction": 1, "signal_form": "breakout", "method": "one rule", "why": "bars since the last close at or below every prior 30 closes, capped at max_bars (rule: extreme=low,form=age:+1; extreme=low,form=recency:-1; extreme=high,form=age:-1)"}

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
= 1 failed, 646 passed, 1 skipped, 75 deselected, 2106 warnings in 141.09s (0:02:21) =


## attempt 2

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "max_bars": 20, "extreme": "low", "form": "age"}
reason: The wish is the same measure as `BarsSinceHighComponent`, the age of the last new closing extreme, taken on the low side and read in the other direction: min(k, `max_bars`) instead of `max_bars` − min(k, `max_bars`). No config step gives either the low side or that mirror, so the whole class is written again with two settings, `extreme` and `form`, whose defaults keep today's output. Its original parameter checks are kept: a `lookback` or `max_bars` below 1, not an integer, or a bool raises.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `form` ("recency") | k = the number of bars since the last bar i in t-`max_bars` .. t (k = 0 on bar t) that sets a new closing extreme against its prior `lookback` closes; k = `max_bars` when no such bar is in that span. With `extreme` "high", a new extreme is close[i] > max(close[i-`lookback`] .. close[i-1]). With `extreme` "low", it is close[i] <= min(close[i-`lookback`] .. close[i-1]). `form` "recency": `max_bars` − min(k, `max_bars`). `form` "age": min(k, `max_bars`) | 0 to `max_bars`, integers, never negative, no direction. "recency" is `max_bars` on the bar of a new extreme and falls by one each bar after it. "age" is 0 there, rises by one each bar the extreme holds and stays at `max_bars` once the extreme is older | regime measure | bars | `lookback` + `max_bars` + 1 (41; 51 at the wished settings) | closes only (last `lookback` + `max_bars` + 1 rows). A NaN close among them gives NaN. These settings raise when the component is built: `lookback` or `max_bars` below 1, not an integer, or a bool; `extreme` other than "high" or "low"; `form` other than "recency" or "age" | stateless. `extreme` "high" with `form` "recency" (the defaults) is the original output, unchanged. A new high needs a strictly higher close. A new low counts ties (at or below), as wished. "age" is `max_bars` minus "recency", which no config step gives (`negate` is not it), hence the setting. It jumps at a new extreme, so it is for regime rules, not a forecast source. On 1d bars the wished settings give the days since the last close at or below its prior 30 closes, capped at 20 |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    Age of the last new closing extreme, on every bar.

        For back = 0 .. max_bars, bar i = t - back is a new extreme when
            extreme = "high" (default): close[i] >  max(close[i-lookback] .. close[i-1])
            extreme = "low":            close[i] <= min(close[i-lookback] .. close[i-1])
        k = the smallest such back (0 when bar t itself is one); k = max_bars when none is found.
        form = "recency" (default): raw_value = max_bars - min(k, max_bars)
        form = "age":               raw_value = min(k, max_bars)

    The defaults (extreme "high", form "recency") give the original output, unchanged:
    max(0, max_bars - k) for the last new closing high.
    Range: 0 to max_bars, integers, never negative, no direction. "recency" is max_bars on the bar of a new
    extreme and falls by one each bar after it. "age" is 0 there, grows by one each bar the extreme holds and
    stays at max_bars once the extreme is older.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN close among the last lookback + max_bars + 1 rows gives NaN.
    Building the component raises for a lookback or max_bars below 1, not an integer, or a bool; an extreme
    other than "high" or "low"; or a form other than "recency" or "age".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last lookback + max_bars + 1 rows up to and
    including bar t (the last row of data); each candidate bar i is compared with closes before it only.
    """

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = self._int_param("lookback", 20)
        self.max_bars = self._int_param("max_bars", 20)
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.form = self.parameters.get("form", "recency")
        if self.form not in ("recency", "age"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'recency' or 'age', got {self.form!r}")
        self._raw_value = 0.0

    def _int_param(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        try:
            fv = float(v)
        except (TypeError, ValueError):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        if not np.isfinite(fv) or fv != int(fv) or int(fv) < 1:
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        return int(fv)

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data["close"].astype(float).to_numpy()
        n = len(closes)
        need = self.get_required_periods()
        if np.isnan(closes[n - need:]).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = n - 1
        k = self.max_bars
        for back in range(self.max_bars + 1):
            i = t - back
            prior = closes[i - self.lookback:i]
            c = closes[i]
            if self.extreme == "high":
                hit = c > prior.max()
            else:
                hit = c <= prior.min()
            if hit:
                k = back
                break
        age = min(k, self.max_bars)
        if self.form == "age":
            self._raw_value = float(age)
        else:
            self._raw_value = float(self.max_bars - age)
        self.confidence = 1.0
        self.debug_info = {"bars_since": k, "extreme": self.extreme, "form": self.form}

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
    form = params.get("form", "recency")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    first = t - max_bars - lookback
    for j in range(first, t + 1):
        if c[j] != c[j]:
            return float("nan")
    found = None
    back = 0
    while back <= max_bars:
        i = t - back
        is_extreme = True
        for j in range(i - lookback, i):
            if extreme == "high":
                if not c[i] > c[j]:
                    is_extreme = False
            else:
                if not c[i] <= c[j]:
                    is_extreme = False
        if is_extreme:
            found = back
            break
        back = back + 1
    if found is None:
        found = max_bars
    age = found if found < max_bars else max_bars
    if form == "age":
        return float(age)
    return float(max_bars - age)
```

classing: {"information": "price", "reading": "break", "source_of_return": "by sign", "direction": 1, "signal_form": "breakout", "method": "one rule", "why": "bars since the last close that set a new extreme against its prior lookback closes (extreme=low, form=age: 0 on a new closing low, grows while the low holds; extreme=high, form=recency: max_bars on a new closing high, falls after it)"}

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
= 1 failed, 646 passed, 1 skipped, 75 deselected, 2106 warnings in 165.79s (0:02:45) =


## attempt 3

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "side": "low", "form": "age"}
reason: The wished measure is the age of the last record close. `BarsSinceHighComponent` already computes this for record highs. A record low is the same measure against the other extreme, so it becomes a new `side` setting. The wish wants the count k itself, and `BarsSinceHighComponent` outputs `max_bars` − k. No config step adds a constant, so a new `form` setting is needed too. The class is rewritten whole with both settings. Its defaults keep today's output, and its parameter checks raise `ValueError` for any `lookback` or `max_bars` that is not an integer ≥ 1.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `side` ("high"), `form` ("recency") | k = the bars since the last record bar i (k = 0 on that bar). With `side` "high", a record bar has close[i] strictly above every one of close[i-`lookback`] .. close[i-1]. With `side` "low", it has close[i] at or below every one of them. k is taken as `max_bars` when no record bar is among bars t-`max_bars`+1 .. t. `form` "recency": max(0, `max_bars` − k). `form` "age": min(k, `max_bars`) | "recency": 0 to `max_bars`, `max_bars` on the record bar, one less each bar after it. "age": 0 to `max_bars`, 0 on the record bar, one more each bar after it. Integers, never negative; no direction | regime measure | bars | `lookback` + `max_bars` + 1 (41) | closes only (last `lookback` + `max_bars` + 1 rows). A NaN close among them gives NaN. These settings raise when the component is built: `lookback` or `max_bars` not an integer >= 1, `side` other than "high" or "low", `form` other than "recency" or "age" | stateless. `side` "high" with `form` "recency" (the defaults) is the original output, unchanged. "low" is the record-low mirror; a tie counts as a new low, as the wish asks. "age" is `max_bars` minus "recency", which no config step gives (none adds a constant), hence the setting. It jumps on a record bar (to `max_bars` with "recency", to 0 with "age"), so it is for regime rules, not a forecast source. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How recent the last record close is, on every bar.

        A record bar i: side "high" (default): close[i] > max(close[i-lookback] .. close[i-1])  (strict)
                        side "low":            close[i] <= min(close[i-lookback] .. close[i-1]) (ties count)
        k = t - i for the most recent record bar i in t-max_bars+1 .. t (k = 0 when bar t is one);
            k = max_bars when none of those bars is a record bar.
        form "recency" (default): raw_value = max(0, max_bars - k)
        form "age":               raw_value = min(k, max_bars)

    side "high" with form "recency" is the original output, unchanged. With lookback 30, side "low" and form
    "age", the output is the bars since the last close at or below its prior 30 closes, capped at max_bars.
    Range: 0 to max_bars, integers, never negative, no direction. It jumps on a record bar, so it is a regime
    measure.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN close among the last lookback + max_bars + 1 rows gives NaN.
    Building it raises ValueError for a lookback or max_bars that is not an integer >= 1, a side other than
    "high" or "low", or a form other than "recency" or "age".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last lookback + max_bars + 1 rows of data,
    the last of which is bar t; no later row exists in data.
    """

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = self._positive_int("lookback", 20)
        self.max_bars = self._positive_int("max_bars", 20)
        self.side = self.parameters.get("side", "high")
        if self.side not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: side must be 'high' or 'low', got {self.side!r}")
        self.form = self.parameters.get("form", "recency")
        if self.form not in ("recency", "age"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'recency' or 'age', got {self.form!r}")
        self._raw_value = 0.0

    def _positive_int(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        try:
            iv = int(v)
        except (TypeError, ValueError):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        if iv != v or iv < 1:
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        return iv

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-need:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {"nan_close": True}
            return
        t = len(c) - 1
        k = self.max_bars
        for j in range(self.max_bars):
            i = t - j
            prior = c[i - self.lookback:i]
            if self.side == "high":
                rec = c[i] > prior.max()
            else:
                rec = c[i] <= prior.min()
            if rec:
                k = j
                break
        if self.form == "age":
            self._raw_value = float(min(k, self.max_bars))
        else:
            self._raw_value = float(max(0, self.max_bars - k))
        self.confidence = 1.0
        self.debug_info = {"bars_since_record": k, "side": self.side, "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.lookback + self.max_bars + 1
```

```python hand
def hand(df, params):
    lookback = int(params.get("lookback", 20))
    max_bars = int(params.get("max_bars", 20))
    side = params.get("side", "high")
    form = params.get("form", "recency")
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    rows = closes[t - (lookback + max_bars) : t + 1]
    for x in rows:
        if x != x:
            return float("nan")

    def is_record(i):
        prior = closes[i - lookback : i]
        if side == "high":
            for p in prior:
                if not closes[i] > p:
                    return False
            return True
        for p in prior:
            if not closes[i] <= p:
                return False
        return True

    k = 0
    while k < max_bars and not is_record(t - k):
        k = k + 1
    # k == max_bars here means no record bar among t-max_bars+1 .. t
    if form == "age":
        return float(k if k < max_bars else max_bars)
    out = max_bars - k
    return float(out if out > 0 else 0)
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "bars since the last close at or below its prior 30 closes, capped at max_bars (side=low, form=age); side=high counts since the last strict closing high"}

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
= 1 failed, 646 passed, 1 skipped, 75 deselected, 2106 warnings in 146.55s (0:02:26) =

