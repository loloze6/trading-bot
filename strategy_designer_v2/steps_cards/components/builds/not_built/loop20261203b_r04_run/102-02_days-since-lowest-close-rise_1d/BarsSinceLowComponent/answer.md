# not built: loop20261203b_r04_run | 102-02_days-since-lowest-close-rise_1d | BarsSinceLowComponent

## attempt 1

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "extreme": "low", "form": "age"}
reason: `BarsSinceHighComponent` counts the bars since the last new closing high, and its output falls as that high gets older (`max_bars` − k). No component reads the side of the lows, and no config step gives k from `max_bars` − k. So the same class is written again with two new settings. `extreme` "low" makes a hit a close at or below every one of its prior `lookback` closes. `form` "age" outputs min(k, `max_bars`). The defaults ("high", "countdown") keep today's output.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `form` ("countdown") | k = the bars since the last bar i whose close was a hit (k = 0 on that bar), searched over bars t .. t-`max_bars`+1. `extreme` "high": a hit is close[i] > every one of close[i-`lookback`] .. close[i-1]. `extreme` "low": a hit is close[i] <= every one of them. `form` "countdown": max(0, `max_bars` − k), and 0 when no hit is found. `form` "age": min(k, `max_bars`), and `max_bars` when no hit is found. At the wished settings (`lookback` 30, "low", "age"): the bars since the last close at or below its prior 30 closes, capped at 20 | 0 to `max_bars`, integers, never negative; no direction. "countdown" is `max_bars` on the day of a hit and falls by one each bar after it. "age" is 0 on the day of a hit and rises by one each bar after it, up to `max_bars` | regime measure | bars | `lookback` + `max_bars` + 1 (41; 51 at the wished settings) | Closes only (the last `lookback` + `max_bars` + 1 rows). A NaN close among them gives NaN. These settings raise when the component is built: `lookback` < 1, `max_bars` < 1, `extreme` other than "high" or "low", `form` other than "countdown" or "age" | Stateless. `extreme` "high" with `form` "countdown" (the defaults) is the original output, unchanged. A high needs a strictly higher close, so a tie is not a new high. A low counts ties (at or below), as the wish asks. "age" is `max_bars` minus "countdown", which no config step gives, hence the setting. The value jumps on a hit (to `max_bars` with "countdown", to 0 with "age"), so it is for regime rules, not a forecast source. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How recent the last new closing extreme is, on every bar:

        For a bar i, prior(i) = close[i-lookback] .. close[i-1] (bar i excluded).
        extreme = "high" (default): bar i is a hit when close[i] >  max(prior(i))  (strictly higher)
        extreme = "low":            bar i is a hit when close[i] <= min(prior(i))  (at or below, ties count)
        k = the smallest k in 0 .. max_bars-1 with bar t-k a hit (k = 0 when bar t itself is a hit).
        form = "countdown" (default): raw_value = max(0, max_bars - k); it is 0 when no hit is found.
        form = "age":                 raw_value = min(k, max_bars); it is max_bars when no hit is found.

    Range: 0 to max_bars, integers, never negative, with no direction. "countdown" is max_bars on the day of a hit
    and falls by one each bar after it. "age" is 0 on the day of a hit and rises by one each bar after it, capped at
    max_bars. Both jump on a hit, so this is a regime measure, not a forecast source.
    The defaults (extreme "high", form "countdown") are the original output, unchanged.
    Warm-up: lookback + max_bars + 1 rows, bar t included.

    NaN: a NaN close among the last lookback + max_bars + 1 rows gives NaN. A missing `close` column raises.
    Building the component raises for a lookback below 1, a max_bars below 1, an extreme other than "high" or
    "low", or a form other than "countdown" or "age".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last lookback + max_bars + 1 rows of data, the
    last of which is bar t; each hit test on bar i reads closes i-lookback .. i only.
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
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'k': None}
            return
        t = len(c) - 1
        found = None
        for k in range(self.max_bars):
            i = t - k
            prior = c[i - self.lookback:i]
            if self.extreme == "high":
                hit = c[i] > prior.max()
            else:
                hit = c[i] <= prior.min()
            if hit:
                found = k
                break
        if self.form == "countdown":
            value = 0 if found is None else max(0, self.max_bars - found)
        else:
            value = self.max_bars if found is None else min(found, self.max_bars)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'k': found, 'extreme': self.extreme, 'form': self.form}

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
    form = params.get("form", "countdown")
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    # rows read: t-lookback-max_bars .. t
    first = t - lookback - max_bars
    for j in range(first, t + 1):
        if closes[j] != closes[j]:
            return float("nan")
    k_found = None
    k = 0
    while k < max_bars:
        i = t - k
        is_hit = True
        for j in range(i - lookback, i):
            if extreme == "high":
                if not closes[i] > closes[j]:
                    is_hit = False
                    break
            else:
                if not closes[i] <= closes[j]:
                    is_hit = False
                    break
        if is_hit:
            k_found = k
            break
        k = k + 1
    if form == "countdown":
        if k_found is None:
            return 0.0
        return float(max(0, max_bars - k_found))
    if k_found is None:
        return float(max_bars)
    return float(min(k_found, max_bars))
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the bars since the last close at or below its prior 30 closes (a new 30-day closing low), capped at max_bars"}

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
= 1 failed, 639 passed, 1 skipped, 75 deselected, 2106 warnings in 111.76s (0:01:51) =


## attempt 2

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "extreme": "low", "form": "count"}
reason: `BarsSinceHighComponent` already counts the bars since a closing extreme of the prior `lookback` closes. A new low is that same measure against another extreme, so it becomes an `extreme` setting. The wished rising count k is `max_bars` minus today's output, which no config step gives, so it becomes a `form` setting. Both defaults keep today's output exactly. The settings are checked as integers of at least 1, as the existing bad-parameter test requires.

table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `form` ("remaining") | k = the bars since the last bar i (i = t-k) whose close is the event: with `extreme` "high", close[i] > max(close[i-`lookback`] .. close[i-1]); with `extreme` "low", close[i] <= min(close[i-`lookback`] .. close[i-1]). k = 0 on that bar. `form` "remaining": max(0, `max_bars` − k). `form` "count": min(k, `max_bars`). With `lookback` 30, "low", "count": the bars since the last close at or below each of its prior 30 closes, capped at `max_bars` | 0 to `max_bars`, integers, never negative; no direction. "remaining" is `max_bars` on the day of the event, one less each bar after, and 0 once the event is older than `max_bars` bars. "count" is 0 on the day of the event, one more each bar after, and `max_bars` once the event is older | regime measure | bars | `lookback` + `max_bars` + 1 (41) | closes only (last `lookback` + `max_bars` + 1 rows). A NaN close among them gives NaN. These settings raise when the component is built: `lookback` or `max_bars` not an integer >= 1, `extreme` other than "high" or "low", `form` other than "remaining" or "count" | stateless. `extreme` "high" with `form` "remaining" (the defaults) is the original output, unchanged. A high needs a strictly higher close. A low counts at or below, as wished, so a close tying the prior low is a new low. "count" is `max_bars` minus "remaining", which no config step gives, hence the setting. Both forms jump at an event (to `max_bars` or to 0), so they are for regime rules, not a forecast source. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How recent the last new closing extreme is, in bars:

        event on bar i:
            extreme = "high" (default): close[i] >  max(close[i-lookback] .. close[i-1])
            extreme = "low":            close[i] <= min(close[i-lookback] .. close[i-1])
        k = t - i for the most recent event bar i in t-max_bars .. t (k = 0 on that bar);
            k = max_bars + 1 when no event lies in that span
        form = "remaining" (default): raw_value = max(0, max_bars - k)
        form = "count":               raw_value = min(k, max_bars)

    The defaults (extreme "high", form "remaining") are the original output, unchanged.
    With lookback 30, extreme "low" and form "count", the value is the number of bars since the last close at or
    below each of its prior 30 closes. It is capped at max_bars, rises by one with each bar that sets no new low,
    and drops to 0 on a new low.
    Range: 0 to max_bars, integers, never negative; no direction. It jumps at an event, so it is a regime measure.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN close among the last lookback + max_bars + 1 rows gives NaN.
    Building the component raises for a lookback or max_bars that is not an integer >= 1, an extreme other than
    "high" or "low", or a form other than "remaining" or "count".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last lookback + max_bars + 1 rows of data, bar t
    (the last row) included; every event test on bar i reads closes i-lookback .. i <= t.
    """

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = self._positive_int("lookback", 20)
        self.max_bars = self._positive_int("max_bars", 20)
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.form = self.parameters.get("form", "remaining")
        if self.form not in ("remaining", "count"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'remaining' or 'count', got {self.form!r}")
        self._raw_value = 0.0

    def _positive_int(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool) or not isinstance(v, (int, float, np.integer, np.floating)):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        try:
            iv = int(v)
        except (TypeError, ValueError, OverflowError):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        if float(v) != float(iv) or iv < 1:
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {v!r}")
        return iv

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = n - 1
        k = self.max_bars + 1
        for j in range(self.max_bars + 1):
            i = t - j
            prior = c[i - self.lookback:i]
            if self.extreme == "high":
                hit = c[i] > prior.max()
            else:
                hit = c[i] <= prior.min()
            if hit:
                k = j
                break
        if self.form == "count":
            self._raw_value = float(min(k, self.max_bars))
        else:
            self._raw_value = float(max(0, self.max_bars - k))
        self.confidence = 1.0
        self.debug_info = {"bars_since_event": k, "extreme": self.extreme, "form": self.form}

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
    form = params.get("form", "remaining")
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    first = t - max_bars - lookback
    for idx in range(first, t + 1):
        if closes[idx] != closes[idx]:
            return float("nan")
    k = max_bars + 1
    for back in range(0, max_bars + 1):
        i = t - back
        is_event = True
        for p in range(i - lookback, i):
            if extreme == "high":
                if not closes[i] > closes[p]:
                    is_event = False
            else:
                if not closes[i] <= closes[p]:
                    is_event = False
        if is_event:
            k = back
            break
    if form == "count":
        return float(k if k < max_bars else max_bars)
    rem = max_bars - k
    return float(rem if rem > 0 else 0)
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "bars since the last close at or below each of its prior 30 closes, capped at max_bars (extreme=low, form=count; default: max_bars minus bars since a new closing high)"}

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
= 1 failed, 639 passed, 1 skipped, 75 deselected, 2106 warnings in 104.11s (0:01:44) =


## attempt 3

answer: built
class: BarsSinceHighComponent
settings: {"lookback": 30, "extreme": "low", "form": "age"}
reason: `BarsSinceHighComponent` already measures the bars since the last closing extreme, but only from a new high and only as the countdown `max_bars` − k. No config step gives k itself, because `negate` is not `max_bars` minus a value. So the same class gets two settings: `extreme` "low", where a close at or below every one of its prior `lookback` closes counts, and `form` "age", which outputs k capped at `max_bars`. The defaults keep today's output. Every bad setting raises `ValueError` when the component is built, including non-integer, boolean or missing `lookback` and `max_bars` and values below 1, so the existing bad-parameter checks hold.
table: Regime measures
row: | `BarsSinceHighComponent` | `lookback` (20), `max_bars` (20), `extreme` ("high"), `form` ("countdown") | k = the bars since the last bar i (k = t − i, 0 on that bar) whose close is a closing extreme against its prior `lookback` closes. With `extreme` "high", close[i] > every close[i-`lookback`] .. close[i-1]. With `extreme` "low", close[i] <= every one of them. The search covers i = t .. t-`max_bars`, and k = `max_bars` when no such bar is found. `form` "countdown": max(0, `max_bars` − k). `form` "age": min(k, `max_bars`) | 0 to `max_bars`, integers, never negative; no direction. "countdown" is `max_bars` on the extreme's bar and falls by one each bar after it. "age" is 0 on the extreme's bar, rises by one each bar without a new extreme, and stays at `max_bars` once the extreme is older | regime measure | bars | `lookback` + `max_bars` + 1 (41) | closes only (last `lookback` + `max_bars` + 1 rows). A NaN close among them gives NaN. These settings raise when the component is built: `lookback` or `max_bars` not an integer >= 1 (booleans and non-integral values included), `extreme` other than "high" or "low", `form` other than "countdown" or "age" | stateless. `extreme` "high" with `form` "countdown" (the defaults) is the original output, unchanged. A high needs a strictly higher close; a low counts a tie ("at or below"). "age" is `max_bars` minus "countdown", which no config step gives, hence the setting. Both forms jump at a new extreme (to `max_bars` or to 0), so the class belongs in regime rules, not as a forecast source. On 1d bars the wished settings give the days since the last 30-day closing low, capped at 20. No `scaling_factor` |

```python class
class BarsSinceHighComponent(SubStrategyComponent):
    """
    How recent the last closing extreme is, on every bar.

        A bar i is an extreme bar when, against its prior `lookback` closes close[i-lookback] .. close[i-1]:
            extreme = "high" (default): close[i] >  every one of them  (a strictly higher close; a tie is not a high)
            extreme = "low":            close[i] <= every one of them  (a close at or below them; a tie counts)
        k = t - i for the most recent extreme bar i in t .. t-max_bars (k = 0 on that bar);
            k = max_bars when no bar of that span is an extreme bar.
        form = "countdown" (default): raw_value = max(0, max_bars - k)
        form = "age":                 raw_value = min(k, max_bars)

    Range and sign: 0 to max_bars, integers, never negative; no direction. "countdown" is max_bars on the extreme's
    bar and falls by one each bar after it; "age" is 0 on the extreme's bar, rises by one each bar without a new
    extreme, and stays at max_bars once the extreme is older. The defaults (extreme "high", form "countdown") are
    the original output, unchanged.
    Warm-up: lookback + max_bars + 1 rows, bar t included.
    NaN: a NaN close among the last lookback + max_bars + 1 rows gives NaN.
    Building the component raises for a lookback or max_bars that is not an integer >= 1, an extreme other than
    "high" or "low", or a form other than "countdown" or "age".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last lookback + max_bars + 1 rows of data, the
    last of which is bar t; no later row is read.
    """

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = self._int_param("lookback", self.parameters.get("lookback", 20))
        self.max_bars = self._int_param("max_bars", self.parameters.get("max_bars", 20))
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"BarsSinceHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.form = self.parameters.get("form", "countdown")
        if self.form not in ("countdown", "age"):
            raise ValueError(f"BarsSinceHighComponent: form must be 'countdown' or 'age', got {self.form!r}")
        self._raw_value = 0.0

    @staticmethod
    def _int_param(key, value):
        if isinstance(value, bool) or value is None:
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {value!r}")
        try:
            f = float(value)
        except (TypeError, ValueError):
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {value!r}")
        if not np.isfinite(f) or f != int(f) or int(f) < 1:
            raise ValueError(f"BarsSinceHighComponent: {key} must be an integer >= 1, got {value!r}")
        return int(f)

    def update(self, data):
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
        t = len(c) - 1
        k = self.max_bars
        for j in range(self.max_bars + 1):
            i = t - j
            prior = c[i - self.lookback:i]
            if self.extreme == "high":
                hit = bool(c[i] > prior.max())
            else:
                hit = bool(c[i] <= prior.min())
            if hit:
                k = j
                break
        if self.form == "countdown":
            self._raw_value = float(max(0, self.max_bars - k))
        else:
            self._raw_value = float(min(k, self.max_bars))
        self.confidence = 1.0
        self.debug_info = {'bars_since_extreme': k, 'extreme': self.extreme, 'form': self.form}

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
    form = params.get("form", "countdown")
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    first = t - max_bars - lookback
    for x in closes[first:t + 1]:
        if x != x:
            return float("nan")

    def is_extreme(i):
        for m in range(1, lookback + 1):
            p = closes[i - m]
            if extreme == "high":
                if not closes[i] > p:
                    return False
            else:
                if not closes[i] <= p:
                    return False
        return True

    k = max_bars
    j = 0
    while j <= max_bars:
        if is_extreme(t - j):
            k = j
            break
        j = j + 1
    if form == "countdown":
        v = max_bars - k
        return float(v if v > 0 else 0)
    return float(k if k < max_bars else max_bars)
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "breakout", "method": "one rule", "why": "bars since the last close beyond its prior lookback-bar closing extreme (high: strictly above; low: at or below), as a countdown from max_bars or as the capped age"}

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
= 1 failed, 639 passed, 1 skipped, 75 deselected, 2106 warnings in 105.81s (0:01:45) =

