# not built: n1218_together_run | 133-01_broad-fall-coin-rebounds_1d | OtherCoinsFallShareComponent

## attempt 1

answer: built
class: CoinsMovingTogetherComponent
settings: {"period": 3, "move": "period", "coins": "others", "form": "fall_share"}
reason: The wished measure is the breadth of the run's coins' move. `CoinsMovingTogetherComponent` already computes breadth, but only as the mean of one-bar net breadth over all coins including the traded one, so it is the same measure with another window, base and statistic. Under rule 1 that means one component with settings, so I rewrote the whole class with three new settings: `move`, `coins` and `form`. Their defaults keep today's output.

table: Directional components
row: | `CoinsMovingTogetherComponent` | `period` (20), `move` ("bar"), `coins` ("all"), `form` ("net") | Coins counted are the traded coin (`close`) and every `other_close_<k>` (`coins` "all"), or the `other_close_<k>` only (`coins` "others"). A coin counts between two rows when both of its closes there are finite; it rose when the later close is above the earlier one and fell when below. B(a, b) = (rose − fell) / counted (`form` "net") or fell / counted (`form` "fall_share"), between rows a and b. `move` "bar": mean of B(i-1, i) over i = t-`period`+1 .. t. `move` "period": B(t-`period`, t). At the wished settings: (number of other coins with other_close_k[t] < other_close_k[t-3]) / (number of other coins with both closes present) | "net": −1 to +1, signed, positive when more coins rose than fell. "fall_share": 0 to 1, never negative, growing as more coins fell. Steps of 1/counted (averaged over rows with "bar") | graded | share of coins (dimensionless) | `period` + 1 (21; 4 at the wished settings) | `close` (with "all") and the `other_close_<k>` columns of the feed family `other_coins`. A coin without both closes at a row pair is not counted. A row pair where no coin counts gives NaN (with "bar", NaN if any row of the window has none). With "all" on real bars the traded coin always counts. These settings raise when the component is built: `period` < 1, `move` other than "bar" or "period", `coins` other than "all" or "others", `form` other than "net" or "fall_share" | stateless. `move` "bar", `coins` "all", `form` "net" (the defaults) is the original output, unchanged. "period" reads the breadth of the `period`-bar move at bar t instead of averaging one-bar breadth. "others" leaves the traded coin out. "fall_share" counts fallers only; no config step gives it from "net", because unchanged coins and the constant break any mirror. An unchanged coin is in the denominator only. On 1d bars the wished settings give the share of the run's other coins that closed lower than 3 days ago. No `scaling_factor`: scale it with transforms |

```python class
class CoinsMovingTogetherComponent(SubStrategyComponent):
    """
    Breadth of the run's market move: how many coins moved the same way.

        Coins: the traded coin (column `close`) and every other coin (columns `other_close_<k>`) with
        coins = "all" (default); the other coins only with coins = "others".
        A coin counts between rows a < b when its closes at a and at b are both finite;
        it rose if close[b] > close[a], fell if close[b] < close[a] (unchanged: neither).
        B(a, b) = (rose - fell) / counted      form = "net" (default)
        B(a, b) = fell / counted               form = "fall_share"
        move = "bar" (default):  raw = mean of B(i-1, i) over i = t-period+1 .. t
        move = "period":         raw = B(t-period, t)

    The defaults are the original output, unchanged. Range: "net" -1 to +1, signed; "fall_share" 0 to 1,
    never negative, growing as more coins fell. Graded in steps of 1/counted.
    Warm-up: period + 1 rows, bar t included.

    NaN: a row pair where no coin counts gives NaN; with move "bar", any such pair in the window gives NaN.
    A missing `close` column raises.
    Building the component raises for period < 1, move not "bar"/"period", coins not "all"/"others",
    form not "net"/"fall_share".

    WHY THIS CANNOT LEAK: it reads only the `close` and `other_close_<k>` columns of rows t-period .. t
    (the last period + 1 rows of data); each other coin's bar is closed by bar t's close.
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="CoinsMovingTogether", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"CoinsMovingTogetherComponent: period must be >= 1, got {self.period}")
        self.move = self.parameters.get("move", "bar")
        if self.move not in ("bar", "period"):
            raise ValueError(f"CoinsMovingTogetherComponent: move must be 'bar' or 'period', got {self.move!r}")
        self.coins = self.parameters.get("coins", "all")
        if self.coins not in ("all", "others"):
            raise ValueError(f"CoinsMovingTogetherComponent: coins must be 'all' or 'others', got {self.coins!r}")
        self.form = self.parameters.get("form", "net")
        if self.form not in ("net", "fall_share"):
            raise ValueError(f"CoinsMovingTogetherComponent: form must be 'net' or 'fall_share', got {self.form!r}")
        self._raw_value = 0.0

    @staticmethod
    def _other_close_columns(data):
        pre = "other_close_"
        found = []
        for c in data.columns:
            s = str(c)
            if s.startswith(pre) and s[len(pre):].isdigit():
                found.append((int(s[len(pre):]), c))
        found.sort(key=lambda x: x[0])
        return [c for _, c in found]

    def _breadth(self, series, a, b):
        rose = 0
        fell = 0
        counted = 0
        for s in series:
            x0 = s[a]
            x1 = s[b]
            if not (np.isfinite(x0) and np.isfinite(x1)):
                continue
            counted += 1
            if x1 > x0:
                rose += 1
            elif x1 < x0:
                fell += 1
        if counted == 0:
            return float("nan")
        if self.form == "fall_share":
            return fell / counted
        return (rose - fell) / counted

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.period + 1
        window = data.iloc[-n:]
        cols = []
        if self.coins == "all":
            cols.append("close")
        cols.extend(self._other_close_columns(data))
        series = [pd.to_numeric(window[c], errors="coerce").to_numpy(dtype=float) for c in cols]
        last = n - 1
        if self.move == "period":
            value = self._breadth(series, 0, last)
        else:
            vals = [self._breadth(series, i - 1, i) for i in range(1, n)]
            value = float("nan") if any(np.isnan(v) for v in vals) else float(sum(vals) / len(vals))
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'coins_columns': len(cols), 'move': self.move, 'form': self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1
```

```python hand
def hand(df, params):
    p = int(params.get("period", 20))
    move = params.get("move", "bar")
    coins = params.get("coins", "all")
    form = params.get("form", "net")
    names = []
    if coins == "all":
        names.append("close")
    ks = []
    for c in list(df.columns):
        s = str(c)
        if s.startswith("other_close_") and s[12:].isdigit():
            ks.append(int(s[12:]))
    ks.sort()
    for k in ks:
        names.append("other_close_" + str(k))
    cols = []
    for nm in names:
        vals = []
        for x in list(df[nm]):
            try:
                v = float(x)
            except (TypeError, ValueError):
                v = float("nan")
            vals.append(v)
        cols.append(vals)
    t = len(df) - 1

    def ok(v):
        return v == v and v not in (float("inf"), float("-inf"))

    def breadth(a, b):
        up = 0
        down = 0
        n = 0
        for vals in cols:
            if ok(vals[a]) and ok(vals[b]):
                n += 1
                if vals[b] > vals[a]:
                    up += 1
                if vals[b] < vals[a]:
                    down += 1
        if n == 0:
            return float("nan")
        if form == "fall_share":
            return down / n
        return (up - down) / n

    if move == "period":
        return breadth(t - p, t)
    total = 0.0
    for i in range(t - p + 1, t + 1):
        v = breadth(i - 1, i)
        if v != v:
            return float("nan")
        total += v
    return total / p
```

classing: {"information": "price + macro and other markets", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "share of the run's other coins whose close fell over the last `period` bars (form=fall_share:-1, default net breadth:+1)"}

checks:
the bot's suite fails:
hours=1)

tests/test_proof_rounding.py:22
  /home/user/trading-bot/trading-bot/tests/test_proof_rounding.py:22: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    H = pd.Timedelta(hours=1)

tests/test_read_path_seal_guard.py:32
  /home/user/trading-bot/trading-bot/tests/test_read_path_seal_guard.py:32: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    _INSIDE = _LO + pd.Timedelta(days=31)

live/tools/run_report.py:46
  /home/user/trading-bot/trading-bot/live/tools/run_report.py:46: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    HOUR = pd.Timedelta(hours=1)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_aux_feed_agg_last_resample.py::test_agg_last_feed_forward_fills_when_no_reading_falls_in_the_candle
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
============ 1 failed, 4 passed, 76 deselected, 5 warnings in 4.29s ============


## attempt 2

answer: built
class: OtherCoinsFallShareComponent
settings: {"period": 3}
reason: No catalogue component computes this share. `CoinsMovingTogetherComponent` averages (rose − fell) / counted over one-bar moves and includes the traded coin. The wish is the share of the other coins alone whose `period`-bar close fell, so it needs a new class.

table: Regime measures
row: | `OtherCoinsFallShareComponent` | `period` (3) | F / N. N = the number of other coins k with other_close_<k>[t] and other_close_<k>[t-`period`] both present. F = the number of those coins with other_close_<k>[t] < other_close_<k>[t-`period`] | 0 to 1, never negative; no direction of the traded coin. 0 when none of the other coins fell over `period` bars, 1 when all did. It grows by 1/N for each further coin that fell | regime measure | dimensionless (share of the other coins) | `period` + 1 (4) | the `other_close_<k>` columns of the feed family `other_coins` (bars t and t-`period`). A coin with a missing close at either bar is not counted. No coin counted (or no `other_close_` column) gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | stateless. An unchanged close counts in N, not in F. It reads the other coins only, not the traded coin's own close. It steps by 1/N as a coin's close crosses its close `period` bars earlier. Not `CoinsMovingTogetherComponent`, which counts one-bar moves, includes the traded coin and averages over rows. On 1d bars the default gives the share of the run's other coins whose close is below its close 3 days ago. No `scaling_factor`: scale it with transforms |

```python class
class OtherCoinsFallShareComponent(SubStrategyComponent):
    """
    Share of the run's other coins that fell over the last `period` bars:

        for each other coin k (columns other_close_<k> of the `other_coins` feed family)
        whose closes at bar t and at bar t-period are both present:
            counted N += 1
            fell    F += 1 if other_close_<k>[t] < other_close_<k>[t-period]
        raw_value = F / N

    Range: 0 to 1, never negative. It is 0 when no counted coin fell and 1 when every counted coin fell. It grows
    by 1/N for each further coin below its close `period` bars earlier. An unchanged close counts in N, not in F.
    The traded coin's own close is not read.
    Warm-up: period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the other_close_<k> columns at the last row (bar t) and at the row
    `period` rows before it; each other coin's bar is closed by bar t's close.

    NaN: a coin with a missing (NaN) close at either bar is not counted. When no coin is counted (or no
    other_close_ column exists), the output is NaN.
    Building the component raises for a period that is not an integer >= 1.
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="OtherCoinsFallShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 3)
        if isinstance(p, bool):
            raise ValueError(f"OtherCoinsFallShareComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"OtherCoinsFallShareComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"OtherCoinsFallShareComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        prefix = "other_close_"
        cols = []
        for c in data.columns:
            name = str(c)
            if name.startswith(prefix) and name[len(prefix):].isdigit():
                cols.append(c)
        counted = 0
        fell = 0
        for c in cols:
            col = pd.to_numeric(data[c], errors="coerce")
            now = float(col.iloc[-1])
            then = float(col.iloc[-1 - self.period])
            if not (np.isfinite(now) and np.isfinite(then)):
                continue
            counted += 1
            if now < then:
                fell += 1
        if counted == 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(fell) / float(counted)
        self.confidence = 1.0
        self.debug_info = {"counted": counted, "fell": fell, "period": self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 3))
    n_rows = len(df)
    t = n_rows - 1
    counted = 0
    fell = 0
    for name in list(df.columns):
        s = str(name)
        if not s.startswith("other_close_"):
            continue
        suffix = s[len("other_close_"):]
        if not suffix.isdigit():
            continue
        values = list(df[name])
        a = values[t]
        b = values[t - p]
        try:
            a = float(a)
            b = float(b)
        except (TypeError, ValueError):
            continue
        if math.isnan(a) or math.isnan(b) or math.isinf(a) or math.isinf(b):
            continue
        counted = counted + 1
        if a < b:
            fell = fell + 1
    if counted == 0:
        return float("nan")
    return fell / counted
```

classing: {"information": "macro and other markets", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "the share of the run's other coins whose close is below its close `period` bars earlier"}

checks:
the bot's suite fails:
hours=1)

tests/test_proof_rounding.py:22
  /home/user/trading-bot/trading-bot/tests/test_proof_rounding.py:22: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    H = pd.Timedelta(hours=1)

tests/test_read_path_seal_guard.py:32
  /home/user/trading-bot/trading-bot/tests/test_read_path_seal_guard.py:32: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    _INSIDE = _LO + pd.Timedelta(days=31)

live/tools/run_report.py:46
  /home/user/trading-bot/trading-bot/live/tools/run_report.py:46: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    HOUR = pd.Timedelta(hours=1)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_aux_feed_agg_last_resample.py::test_agg_last_feed_forward_fills_when_no_reading_falls_in_the_candle
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
============ 1 failed, 4 passed, 76 deselected, 5 warnings in 3.32s ============


## attempt 3

answer: built
class: OtherCoinsFallShareComponent
settings: {"period": 3}
reason: No catalogue component gives the share of the run's other coins whose close at bar t is below their close `period` bars earlier. `CoinsMovingTogetherComponent` is different: it averages one-bar (rose − fell) / counted over `period` rows and includes the traded coin. This new class reads the `other_coins` feed columns, as the five existing consumers do. The failed check, `test_aux_feed_agg_last_resample.py::test_agg_last_feed_forward_fills_when_no_reading_falls_in_the_candle`, tests feed resampling and never builds a component, so this class cannot cause or fix it. The class is given unchanged in substance.

table: Regime measures
row: | `OtherCoinsFallShareComponent` | `period` (3) | (number of other coins k with other_close_<k>[t] < other_close_<k>[t-`period`]) / (number of other coins k with both closes present); a coin with either close missing (NaN or empty) is not counted | 0 to 1 in steps of 1/(coins counted), never negative; 0 when no counted coin fell, 1 when every one did; grows as more of the run's other coins fell over the period | regime measure | share of coins (dimensionless) | `period` + 1 (4) | the feed family `other_coins`: the `other_close_<k>` columns only (bars t and t-`period`); the traded coin's own columns are not read. NaN when no coin counts (no `other_close_<k>` column, or every coin missing a close at t or t-`period`). These settings raise when the component is built: `period` not an integer >= 1 | stateless. A coin whose close is unchanged is not a fall. The traded coin is not in the count. Not `CoinsMovingTogetherComponent`, which averages one-bar breadth (rose minus fell) over `period` rows and counts the traded coin too. The value steps as coins cross their close `period` bars earlier. The market is the run's own list, so another list gives other values. On 1d bars the default gives the share of the run's other coins that closed lower than 3 days ago. No `scaling_factor`: scale it with transforms |

```python class
class OtherCoinsFallShareComponent(SubStrategyComponent):
    """
    Share of the run's other coins that fell over the last `period` bars:

        for each other coin k (columns other_close_<k> of the `other_coins` feed) with both
        other_close_<k>[t] and other_close_<k>[t-period] present (not NaN):
            counted += 1
            fell    += 1 if other_close_<k>[t] < other_close_<k>[t-period]
        raw_value = fell / counted

    Range: 0 to 1, never negative, in steps of 1/counted. It is 0 when no counted coin fell and 1 when
    every one did, and it grows as more of the run's other coins fell over the period. An unchanged close
    is not a fall. The traded coin's own columns are not read.
    Warm-up: period + 1 rows, bar t included.
    NaN: a coin with a missing close at t or t-period is not counted. The output is NaN when no coin
    counts (no other_close_<k> column, or every coin missing a close).
    Building the component raises for a period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the other_close_<k> columns of the last row (bar t) and of the row
    `period` rows before it. Each of those rows holds the other coins' bars closed by that bar's close.
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="OtherCoinsFallShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 3)
        if isinstance(p, bool):
            raise ValueError(f"OtherCoinsFallShareComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"OtherCoinsFallShareComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"OtherCoinsFallShareComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        prefix = "other_close_"
        cols = [c for c in data.columns
                if isinstance(c, str) and c.startswith(prefix) and c[len(prefix):].isdigit()]
        counted = 0
        fell = 0
        for c in cols:
            s = pd.to_numeric(data[c], errors="coerce")
            now = s.iloc[-1]
            then = s.iloc[-1 - self.period]
            if pd.isna(now) or pd.isna(then):
                continue
            counted += 1
            if float(now) < float(then):
                fell += 1
        if counted == 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(fell) / float(counted)
        self.confidence = 1.0
        self.debug_info = {'coins_counted': counted, 'coins_fell': fell, 'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 3))
    rows = len(df)
    t = rows - 1
    names = []
    for c in list(df.columns):
        if isinstance(c, str) and c.startswith("other_close_") and c[12:].isdigit():
            names.append(c)
    counted = 0
    fell = 0
    for c in names:
        closes = list(df[c])
        a = closes[t]
        b = closes[t - p]
        try:
            a = float(a)
            b = float(b)
        except (TypeError, ValueError):
            continue
        if math.isnan(a) or math.isnan(b):
            continue
        counted = counted + 1
        if a < b:
            fell = fell + 1
    if counted == 0:
        return float("nan")
    return fell / counted
```

classing: {"information": "macro and other markets", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "the share of the run's other coins whose close fell over the last period bars (breadth of a fall across the market)"}

checks:
the bot's suite fails:
hours=1)

tests/test_proof_rounding.py:22
  /home/user/trading-bot/trading-bot/tests/test_proof_rounding.py:22: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    H = pd.Timedelta(hours=1)

tests/test_read_path_seal_guard.py:32
  /home/user/trading-bot/trading-bot/tests/test_read_path_seal_guard.py:32: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    _INSIDE = _LO + pd.Timedelta(days=31)

live/tools/run_report.py:46
  /home/user/trading-bot/trading-bot/live/tools/run_report.py:46: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    HOUR = pd.Timedelta(hours=1)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_aux_feed_agg_last_resample.py::test_agg_last_feed_forward_fills_when_no_reading_falls_in_the_candle
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
============ 1 failed, 4 passed, 76 deselected, 5 warnings in 3.07s ============

