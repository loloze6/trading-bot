# not built: n1218_lending_rate_run | 133-01.a1_leverage-cost-continuation-more-coins_1d | LendingRateRelativeToPastComponent

## attempt 1

answer: built
class: LendingRateLevelComponent
settings: {"period": 1, "base": "prior_mean", "base_period": 90}
reason: `LendingRateLevelComponent` reads the same lending rate, but only as a level in percent a year. No setting gives it against its own past, and no config step defines that base exactly. The wished ratio is the same measure set against another base, so it becomes a `base` setting on that class: "prior_mean" divides by the mean over bars t-`base_period` .. t-1 and subtracts 1, and the default "none" keeps today's output.
table: Hedges and filters
row: | `LendingRateLevelComponent` | `period` (1), `base` ("none"), `base_period` (90) | M = mean of `bitfinex_usd_lending` over the last `period` rows, bar t included. `base` "none": M x 365 x 100. `base` "prior_mean": M / P − 1, where P = mean of `bitfinex_usd_lending` over bars t-`base_period` .. t-1 (bar t excluded). At the wished settings: rate[t] / mean(rate[t-90 .. t-1]) − 1 | "none": percent a year, never negative (measured 2016-2026: 5th percentile 3.6, median 11.0, 95th 31.4). "prior_mean": −1 and up, unbounded above, signed. It is 0 when the rate equals its prior mean, positive and growing as the rate rises above it, and negative below it. The value is the same for every coin at a bar | graded | "none": percent a year. "prior_mean": ratio to the prior mean, minus 1 | `period` with "none" (1); max(`period`, `base_period` + 1) with "prior_mean" (91 at the wished settings) | `bitfinex_usd_lending` (a feed: Bitfinex, from 2016-07-31, market-wide, carried forward). A NaN among the rows read, or a missing column, gives NaN. With "prior_mean", a P not above 0 gives NaN (never on real data). These settings raise when the component is built: `period` not an integer >= 1, `base` other than "none" or "prior_mean", `base_period` not an integer >= 1 | stateless. `base` "none" (default) is the original output, unchanged, and `base_period` is read only by "prior_mean". "prior_mean" compares the rate with its own past, and the x 365 x 100 scaling cancels in the ratio. The base excludes bar t, so today's rate cannot raise its own base. No config step gives the ratio to a prior mean, hence the setting. The value is continuous in the rates. On 1d bars the wished settings give today's 30-day dollar lending rate against its mean over the prior 90 days, minus 1. No `scaling_factor`: scale it with transforms |

```python class
class LendingRateLevelComponent(SubStrategyComponent):
    """
    The rate traders pay on Bitfinex to borrow dollars for 30 days for margin (feed `bitfinex_usd_lending`, a rate
    per day), on every bar:

        M = mean(bitfinex_usd_lending[t - period + 1 .. t])            (bar t included)
        base = "none" (default):  raw_value = M x 365 x 100            (percent a year, the original output)
        base = "prior_mean":      raw_value = M / P - 1,
                                  P = mean(bitfinex_usd_lending[t - base_period .. t - 1])   (bar t excluded)

    With period 1, base "prior_mean", base_period 90: rate[t] / mean(rate[t-90 .. t-1]) - 1.
    Range: "none" is never negative (percent a year). "prior_mean" is -1 and up, unbounded above, and signed: 0 at
    the prior mean, positive and growing as the rate rises above it. The value is the same for every coin at a bar.
    Warm-up: period rows ("none"); max(period, base_period + 1) rows ("prior_mean").
    NaN: a NaN among the rows read, or a missing column, gives NaN; with "prior_mean" a P not above 0 gives NaN
    (never on real data). Building the component raises for a period or base_period that is not an integer >= 1,
    or a base other than "none" or "prior_mean".

    WHY THIS CANNOT LEAK: it reads only the `bitfinex_usd_lending` column of the rows up to and including bar t (the
    last row of data), at most the last max(period, base_period + 1) rows; the feed stamps each day at its end and
    carries it forward, so a row holds only a rate known at that bar.
    """

    consumes_feeds = ("bitfinex_usd_lending",)

    def __init__(self, name="LendingRateLevel", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_ge1(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"LendingRateLevelComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"LendingRateLevelComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"LendingRateLevelComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.period = _int_ge1("period", 1)
        self.base = self.parameters.get("base", "none")
        if self.base not in ("none", "prior_mean"):
            raise ValueError(f"LendingRateLevelComponent: base must be 'none' or 'prior_mean', got {self.base!r}")
        self.base_period = _int_ge1("base_period", 90)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "bitfinex_usd_lending" not in data.columns:
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {"error": "missing_column"}
            return
        rate = pd.to_numeric(data["bitfinex_usd_lending"], errors="coerce").astype(float)
        recent = rate.iloc[-self.period:]
        if recent.isna().any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        m = float(recent.mean())
        if self.base == "none":
            self._raw_value = float(m * 365.0 * 100.0)
            self.debug_info = {"mean_rate": m}
        else:
            prior = rate.iloc[-(self.base_period + 1):-1]
            if prior.isna().any():
                self._raw_value = float("nan")
            else:
                p = float(prior.mean())
                self._raw_value = float(m / p - 1.0) if p > 0 else float("nan")
                self.debug_info = {"mean_rate": m, "prior_mean_rate": p}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "prior_mean":
            return max(self.period, self.base_period + 1)
        return self.period
```

```python hand
def hand(df, params):
    period = int(params.get("period", 1))
    base = params.get("base", "none")
    base_period = int(params.get("base_period", 90))
    if "bitfinex_usd_lending" not in df.columns:
        return float("nan")
    r = [float(x) for x in list(df["bitfinex_usd_lending"])]
    t = len(r) - 1
    # recent rows: t-period+1 .. t
    recent = [r[t - k] for k in range(period)]
    for x in recent:
        if x != x:
            return float("nan")
    m = sum(recent) / period
    if base == "none":
        return m * 365.0 * 100.0
    # prior rows: t-base_period .. t-1
    prior = [r[t - k] for k in range(1, base_period + 1)]
    for x in prior:
        if x != x:
            return float("nan")
    p = sum(prior) / base_period
    if not p > 0:
        return float("nan")
    return m / p - 1.0
```

classing: {"information": "derivatives", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the 30-day Bitfinex dollar lending rate against its own mean over the prior 90 days, minus 1 (the cost of leverage above or below its usual level)"}

checks:
the bot's suite fails:
is includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    ts = ts[:gap_point] + [t + pd.Timedelta(hours=gap_hours) for t in ts[gap_point:]]

tests/test_build_core_block_adjusted_significance.py::test_block_adjusted_pvalue_gap_aware_with_a_real_gap
  /home/user/trading-bot/trading-bot/tests/test_build_core_block_adjusted_significance.py:136: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    expected_step = pd.Timedelta(seconds=candle_interval_seconds)

tests/test_build_core_ic_horizons.py: 52 warnings
  /home/user/trading-bot/trading-bot/reporting/run_artifact.py:93: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    span_ok = (ts.shift(-horizon) - ts) == pd.Timedelta(seconds=candle_interval_seconds * horizon)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_built_components.py::test_standard_checks[YieldChangeComponent]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
= 1 failed, 329 passed, 1 skipped, 76 deselected, 1815 warnings in 106.77s (0:01:46) =


## attempt 2

answer: built
class: LendingRateLevelComponent
settings: {"base": "past_mean", "base_period": 90}
reason: `LendingRateLevelComponent` already computes the Bitfinex dollar lending rate, but only as an absolute level. The same rate measured against its own past mean is the same measure with another base, so the rule calls for a setting on that class rather than a new class. A regime rule reads the raw value, so no transform (`ratio_to_mean`, `zscore`) can supply this base. The class is written again with a new setting `base`: its default "none" keeps today's output exactly, and "past_mean" divides by the mean over the `base_period` rows before bar t and subtracts 1.

table: Hedges and filters
row: | `LendingRateLevelComponent` | `period` (1), `base` ("none"), `base_period` (90) | L = mean of `bitfinex_usd_lending` over the last `period` rows, bar t included, x 365 x 100. `base` "none": L. `base` "past_mean": L / M − 1, where M = mean of `bitfinex_usd_lending` over bars t-`base_period` .. t-1 (bar t excluded) x 365 x 100. With `period` 1, "past_mean", `base_period` 90: rate[t] / mean(rate[t-90 .. t-1]) − 1 | "none": percent a year, never negative (measured 2016-2026: 5th percentile 3.6, median 11.0, 95th 31.4). "past_mean": −1 and up, unbounded above, signed; 0 when the rate equals its past mean, positive and growing as it rises above it, negative below it; the same for every coin at a bar | graded | "none": percent a year. "past_mean": ratio to the past mean, minus 1 | `period` with "none" (1); max(`period`, `base_period` + 1) with "past_mean" (91 at the wished settings) | `bitfinex_usd_lending` (a feed: Bitfinex, from 2016-07-31, market-wide, carried forward). A NaN among the rows read, or a missing column, gives NaN. With "past_mean", an M not above 0 gives NaN (never on real data). These settings raise when the component is built: `period` not an integer >= 1, `base` other than "none" or "past_mean", `base_period` not an integer >= 1 | stateless. `base` "none" (default) is the original output, unchanged, and `base_period` is read only by "past_mean". The base excludes bar t, so today's rate cannot raise its own base. Raw values are what regime rules compare, so no transform gives this ratio, hence the setting. Continuous in the rate. On 1d bars the wished settings give today's 30-day dollar loan rate against its mean over the prior 90 days, minus 1. No `scaling_factor`: scale it with transforms |

```python class
class LendingRateLevelComponent(SubStrategyComponent):
    """
    Bitfinex's 30-day dollar lending rate (a rate per day, the day's last loan), in percent a year,
    optionally against its own past mean:

        L = mean(bitfinex_usd_lending[t-period+1 .. t]) x 365 x 100      (bar t included)
        base = "none" (default):  raw_value = L                           (the original output, unchanged)
        base = "past_mean":       M = mean(bitfinex_usd_lending[t-base_period .. t-1]) x 365 x 100  (bar t excluded)
                                  raw_value = L / M - 1

    Range and sign: "none" is in percent a year, never negative. "past_mean" is -1 and up, unbounded above,
    signed: 0 when the rate equals its past mean, positive and growing continuously as the rate rises above it,
    negative below it. Graded; no direction of the price; the same value for every coin at a bar.
    Warm-up: period rows ("none"); max(period, base_period + 1) rows ("past_mean"), bar t included.

    NaN: a NaN (or None) among the rows read, or a missing `bitfinex_usd_lending` column, gives NaN. With
    "past_mean", a past mean not above 0 gives NaN (never seen on real data).
    Building the component raises for a period or base_period that is not an integer >= 1, or a base other
    than "none" or "past_mean".

    WHY THIS CANNOT LEAK: it reads only the `bitfinex_usd_lending` column of the rows up to and including bar t
    (the last row of data): the last `period` rows, and with "past_mean" bars t-base_period .. t-1; the feed's
    value for a day is stamped at that day's end, so a bar never sees a rate published after it.
    """

    consumes_feeds = ("bitfinex_usd_lending",)

    _COL = "bitfinex_usd_lending"

    @staticmethod
    def _int_at_least_one(value, label):
        if isinstance(value, bool):
            raise ValueError(f"LendingRateLevelComponent: {label} must be an integer >= 1, got {value!r}")
        try:
            iv = int(value)
        except (TypeError, ValueError):
            raise ValueError(f"LendingRateLevelComponent: {label} must be an integer >= 1, got {value!r}")
        if iv != value or iv < 1:
            raise ValueError(f"LendingRateLevelComponent: {label} must be an integer >= 1, got {value!r}")
        return iv

    def __init__(self, name="Lending Rate Level", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = self._int_at_least_one(self.parameters.get("period", 1), "period")
        self.base = self.parameters.get("base", "none")
        if self.base not in ("none", "past_mean"):
            raise ValueError(
                f"LendingRateLevelComponent: base must be 'none' or 'past_mean', got {self.base!r}")
        self.base_period = self._int_at_least_one(self.parameters.get("base_period", 90), "base_period")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if self._COL not in data.columns:
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {"error": "missing_column"}
            return
        x = pd.to_numeric(data[self._COL], errors="coerce").astype(float).to_numpy()
        recent = x[len(x) - self.period:]
        if np.isnan(recent).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        level = float(recent.mean()) * 365.0 * 100.0
        if self.base == "none":
            self._raw_value = float(level)
            self.debug_info = {"level": level}
        else:
            past = x[len(x) - 1 - self.base_period:len(x) - 1]
            if np.isnan(past).any():
                self._raw_value = float("nan")
            else:
                past_mean = float(past.mean()) * 365.0 * 100.0
                if not past_mean > 0:
                    self._raw_value = float("nan")
                else:
                    self._raw_value = float(level / past_mean - 1.0)
                self.debug_info = {"level": level, "past_mean": past_mean}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "past_mean":
            return max(self.period, self.base_period + 1)
        return self.period
```

```python hand
def hand(df, params):
    period = int(params.get("period", 1))
    base = params.get("base", "none")
    bp = int(params.get("base_period", 90))
    if "bitfinex_usd_lending" not in df.columns:
        return float("nan")
    rates = []
    for v in list(df["bitfinex_usd_lending"]):
        try:
            f = float(v)
        except (TypeError, ValueError):
            f = float("nan")
        rates.append(f)
    t = len(rates) - 1
    # level: mean of bars t-period+1 .. t, in percent a year
    total = 0.0
    for k in range(period):
        r = rates[t - k]
        if r != r:
            return float("nan")
        total = total + r
    level = total / period * 365.0 * 100.0
    if base == "none":
        return level
    # past base: bars t-bp .. t-1, bar t excluded
    s = 0.0
    for k in range(1, bp + 1):
        r = rates[t - k]
        if r != r:
            return float("nan")
        s = s + r
    past = s / bp * 365.0 * 100.0
    if not past > 0:
        return float("nan")
    return level / past - 1.0
```

classing: {"information": "derivatives", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the dollar margin-lending rate (the price of leverage) against its own mean over the prior base_period days, minus 1; base none gives the plain level"}

checks:
the bot's suite fails:
his includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    ts = ts[:gap_point] + [t + pd.Timedelta(hours=gap_hours) for t in ts[gap_point:]]

tests/test_build_core_block_adjusted_significance.py::test_block_adjusted_pvalue_gap_aware_with_a_real_gap
  /home/user/trading-bot/trading-bot/tests/test_build_core_block_adjusted_significance.py:136: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    expected_step = pd.Timedelta(seconds=candle_interval_seconds)

tests/test_build_core_ic_horizons.py: 52 warnings
  /home/user/trading-bot/trading-bot/reporting/run_artifact.py:93: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    span_ok = (ts.shift(-horizon) - ts) == pd.Timedelta(seconds=candle_interval_seconds * horizon)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_built_components.py::test_standard_checks[YieldChangeComponent]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
= 1 failed, 329 passed, 1 skipped, 76 deselected, 1815 warnings in 95.42s (0:01:35) =


## attempt 3

answer: built
class: LendingRateLevelComponent
settings: {"base": "past_mean", "base_period": 90}
reason: `LendingRateLevelComponent` already computes the Bitfinex dollar lending rate, so the wished measure is that same rate against another base (its own mean over the prior 90 bars). The class is written again with a `base` setting and its `base_period`, and the default "none" keeps today's output exactly. The rate's level is positive on real data, so the ratio to its past mean is finite once warm and moves continuously around 0. The failed check was `YieldChangeComponent`, another class. This class keeps the same feed declaration and adds no module-level code, so it cannot touch other classes.

table: Hedges and filters
row: | `LendingRateLevelComponent` | `period` (1), `base` ("none"), `base_period` (90) | x(i) = mean of `bitfinex_usd_lending` over rows i-`period`+1 .. i. `base` "none": x(t) x 365 x 100. `base` "past_mean": x(t) / mean(x(t-`base_period`) .. x(t-1)) − 1, the base excluding bar t. With `period` 1, "past_mean", `base_period` 90: rate[t] / mean(rate[t-90 .. t-1]) − 1 | "none": 0 and up, never negative (measured 2016-2026: 5th percentile 3.6, median 11.0, 95th 31.4). "past_mean": −1 and up, unbounded above, signed. It is 0 when the rate equals its past mean, positive and growing as the rate rises above it, and negative below it. Both are the same for every coin at a bar | graded | "none": percent a year. "past_mean": ratio to the past mean, minus 1 (dimensionless) | `period` with "none" (1); `period` + `base_period` with "past_mean" (91 at the wished settings) | `bitfinex_usd_lending` (a feed: Bitfinex, from 2016-07-31, market-wide, carried forward). A NaN or None among the rows read, or a missing column, gives NaN. With "past_mean", a past mean not above 0 gives NaN (never on real data). These settings raise when the component is built: `period` not an integer >= 1, `base` other than "none" or "past_mean", `base_period` not an integer >= 1 | stateless. `base` "none" (default) is the original output, unchanged; `base_period` is read only by "past_mean". "past_mean" sets the rate against its own past mean, a base that excludes bar t. `ratio_to_mean` over the component's history is not this window, and no config step subtracts 1, hence the setting. The x 365 x 100 cancels in the ratio. Continuous in the rate. On 1d bars the wished settings give today's 30-day dollar lending rate against its mean over the prior 90 days, minus 1. No `scaling_factor`: scale it with transforms |

```python class
class LendingRateLevelComponent(SubStrategyComponent):
    """
    The Bitfinex 30-day dollar lending rate, as a level or against its own past.

        x(i) = mean(bitfinex_usd_lending[i - period + 1 .. i])            (row i included)
        base = "none" (default):  raw_value = x(t) x 365 x 100            (percent a year, the original output)
        base = "past_mean":       raw_value = x(t) / mean(x(t - base_period) .. x(t - 1)) - 1
                                  (the base excludes bar t; the x 365 x 100 cancels)

    With period 1, base "past_mean" and base_period 90 the output is
    rate[t] / mean(rate[t-90 .. t-1]) - 1.

    Range and sign: "none" is 0 and up, never negative. "past_mean" is -1 and up, unbounded above, and signed:
    0 at the usual level, positive and growing as the rate rises above its past mean, negative below it.
    Graded and continuous in the rate. The value is the same for every coin at a bar.
    Warm-up: period rows ("none"); period + base_period rows ("past_mean"), bar t included.
    NaN: a NaN or None among the rows read, or a missing column, gives NaN. With "past_mean", a past mean that is
    not above 0 gives NaN (never seen on real data).
    Building the component raises for a period or base_period that is not an integer >= 1, or for a base other
    than "none" or "past_mean".

    WHY THIS CANNOT LEAK: it reads only the `bitfinex_usd_lending` column of the last period (+ base_period) rows
    up to and including bar t, the last row of data. The feed stamps each day at its end and carries it forward.
    """

    consumes_feeds = ("bitfinex_usd_lending",)

    def __init__(self, name="Lending rate level", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = self._positive_int(self.parameters.get("period", 1), "period")
        self.base = self.parameters.get("base", "none")
        if self.base not in ("none", "past_mean"):
            raise ValueError(
                f"LendingRateLevelComponent: base must be 'none' or 'past_mean', got {self.base!r}")
        self.base_period = self._positive_int(self.parameters.get("base_period", 90), "base_period")
        self._raw_value = 0.0

    @staticmethod
    def _positive_int(value, label):
        if isinstance(value, bool):
            raise ValueError(f"LendingRateLevelComponent: {label} must be an integer >= 1, got {value!r}")
        try:
            iv = int(value)
        except (TypeError, ValueError):
            raise ValueError(f"LendingRateLevelComponent: {label} must be an integer >= 1, got {value!r}")
        if iv != value or iv < 1:
            raise ValueError(f"LendingRateLevelComponent: {label} must be an integer >= 1, got {value!r}")
        return iv

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "bitfinex_usd_lending" not in data.columns:
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {"error": "missing bitfinex_usd_lending"}
            return
        n = self.get_required_periods()
        rows = pd.to_numeric(data["bitfinex_usd_lending"].iloc[-n:], errors="coerce").astype(float).to_numpy()
        if np.isnan(rows).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        p = self.period
        if self.base == "none":
            self._raw_value = float(np.mean(rows[-p:]) * 365.0 * 100.0)
            self.confidence = 1.0
            self.debug_info = {"rate_mean": float(np.mean(rows[-p:]))}
            return
        bp = self.base_period
        xs = []
        for k in range(bp + 1):
            end = len(rows) - bp + k
            xs.append(float(np.mean(rows[end - p:end])))
        x_t = xs[-1]
        den = float(np.mean(xs[:-1]))
        if not den > 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(x_t / den - 1.0)
        self.confidence = 1.0
        self.debug_info = {"x_t": x_t, "past_mean": den}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "past_mean":
            return self.period + self.base_period
        return self.period
```

```python hand
def hand(df, params):
    p = int(params.get("period", 1))
    base = params.get("base", "none")
    bp = int(params.get("base_period", 90))
    if "bitfinex_usd_lending" not in df.columns:
        return float("nan")
    raw = list(df["bitfinex_usd_lending"])
    vals = []
    for v in raw:
        if v is None:
            vals.append(float("nan"))
        else:
            vals.append(float(v))
    t = len(vals) - 1

    def x_at(i):
        total = 0.0
        for k in range(p):
            total = total + vals[i - k]
        return total / p

    need = p if base == "none" else p + bp
    for v in vals[len(vals) - need:]:
        if v != v:
            return float("nan")
    if base == "none":
        return x_at(t) * 365.0 * 100.0
    total = 0.0
    for j in range(1, bp + 1):
        total = total + x_at(t - j)
    den = total / bp
    if not den > 0:
        return float("nan")
    return x_at(t) / den - 1.0
```

classing: {"information": "derivatives", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the Bitfinex dollar lending rate (the price of leverage) against its own mean over the prior 90 days, minus 1"}

checks:
the bot's suite fails:
his includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    ts = ts[:gap_point] + [t + pd.Timedelta(hours=gap_hours) for t in ts[gap_point:]]

tests/test_build_core_block_adjusted_significance.py::test_block_adjusted_pvalue_gap_aware_with_a_real_gap
  /home/user/trading-bot/trading-bot/tests/test_build_core_block_adjusted_significance.py:136: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    expected_step = pd.Timedelta(seconds=candle_interval_seconds)

tests/test_build_core_ic_horizons.py: 52 warnings
  /home/user/trading-bot/trading-bot/reporting/run_artifact.py:93: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
    span_ok = (ts.shift(-horizon) - ts) == pd.Timedelta(seconds=candle_interval_seconds * horizon)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_built_components.py::test_standard_checks[YieldChangeComponent]
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
= 1 failed, 329 passed, 1 skipped, 76 deselected, 1815 warnings in 93.76s (0:01:33) =

