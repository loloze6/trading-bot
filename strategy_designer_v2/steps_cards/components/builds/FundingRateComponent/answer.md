# FundingRateComponent: n1217_funding_run | 133-06_rise-under-low-funding-squeezes_1d | FundingGapFromAverage

## attempt 1

answer: built
class: FundingRateComponent
settings: {"period": 1, "base": "prior_mean", "base_period": 90}
reason: No component measures the funding rate against its own past average. `FundingRateComponent` gives the rate against zero only, and no config step subtracts two components. The gap is the same quantity, the funding rate in basis points with its sign flipped, read against another base, so it is a `base` setting on that class. The default `base` "none" keeps today's output exactly.

table: Feed-based components (non-OHLCV data)
row: | `FundingRateComponent` | `period` (1), `base` ("none"), `base_period` (90) | F = mean of funding_rate over the last `period` rows, bar t included. `base` "none": −F x 10000. `base` "prior_mean": −(F − P) x 10000, where P = mean of funding_rate over the `base_period` rows before bar t (bars t-`base_period` .. t-1, bar t excluded). With `period` 1, "prior_mean", `base_period` 90: (mean(funding_rate[t-90 .. t-1]) − funding_rate[t]) x 10000 | "none": unbounded, signed; contrarian: negative when funding is positive (longs pay). "prior_mean": unbounded, signed; 0 when the recent rate equals its prior average, positive and growing linearly as the rate sits further below that average, negative above it | graded | basis points of the feed's rate (on the Kraken venue a rate per hour); with "prior_mean", basis points of gap from the prior average | max(2, `period`) with "none" (2); max(2, `period`, `base_period` + 1) with "prior_mean" (91 at the wished settings) | `funding_rate`, carried forward between prints (on 1d bars, the day's last hourly rate). A missing column, or a None or NaN among the rows read (the last `period` rows; with "prior_mean" also bars t-`base_period` .. t-1), gives NaN. A window before a coin's first rate is not run. These settings raise when the component is built: `period` not an integer >= 1, `base` other than "none" or "prior_mean", `base_period` not an integer >= 1 | stateless. `base` "none" (default) is the original output, unchanged, and `base_period` is read only by "prior_mean". "prior_mean" sets the recent rate against its own prior average, which excludes bar t so bar t's rate cannot move its base. No config step subtracts one component from another, hence the setting. Continuous in the rates. On 1d bars the wished settings give how far today's rate sits below its prior 90-day mean, in basis points. `negate` gives the above-average reading. No `scaling_factor`: scale it with transforms |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    The funding rate in basis points, sign flipped, against zero or against its own prior average:

        F = mean(funding_rate[t - period + 1 .. t])                      (bar t included)
        base = "none" (default):   raw_value = -F x 10000
        base = "prior_mean":       P = mean(funding_rate[t - base_period .. t - 1])   (bar t excluded)
                                   raw_value = -(F - P) x 10000

    With period 1, base "prior_mean", base_period 90 the output is
    (mean(funding_rate[t-90 .. t-1]) - funding_rate[t]) x 10000.
    "none" is the original output, unchanged.
    Range and sign: unbounded and signed. "none" is contrarian: it is negative when funding is positive (longs pay).
    "prior_mean" is 0 when the recent rate equals its prior average. It is positive and grows linearly as the rate
    sits below that average, and it is negative above it.
    Units: basis points of the feed's rate (a rate per hour on the Kraken venue).
    Warm-up: max(2, period) rows with "none"; max(2, period, base_period + 1) with "prior_mean".
    NaN: a missing `funding_rate` column, or a None or NaN among the rows read, gives NaN.
    Building raises for a period or base_period that is not an integer >= 1, or for a base other than "none" or
    "prior_mean".

    WHY THIS CANNOT LEAK: it reads only the `funding_rate` column of the rows up to and including bar t (the last row
    of data). That is the last `period` rows, plus, with "prior_mean", bars t-base_period .. t-1. The feed holds on
    each bar the last rate stamped before that bar's close.
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="FundingRate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_ge1(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"FundingRateComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"FundingRateComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"FundingRateComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.period = _int_ge1("period", 1)
        self.base = self.parameters.get("base", "none")
        if self.base not in ("none", "prior_mean"):
            raise ValueError(f"FundingRateComponent: base must be 'none' or 'prior_mean', got {self.base!r}")
        self.base_period = _int_ge1("base_period", 90)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "funding_rate" not in data.columns:
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'error': 'missing funding_rate column'}
            return
        f = pd.to_numeric(data["funding_rate"], errors="coerce").astype(float)
        recent = f.iloc[-self.period:]
        if recent.isna().any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        level = float(recent.mean())
        if self.base == "none":
            self._raw_value = float(-level * 10000.0)
            self.debug_info = {'mean_rate': level}
        else:
            prior = f.iloc[-self.base_period - 1:-1]
            if prior.isna().any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            p = float(prior.mean())
            self._raw_value = float(-(level - p) * 10000.0)
            self.debug_info = {'mean_rate': level, 'prior_mean_rate': p}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "prior_mean":
            return max(2, self.period, self.base_period + 1)
        return max(2, self.period)
```

```python hand
def hand(df, params):
    period = int(params.get("period", 1))
    base = params.get("base", "none")
    base_period = int(params.get("base_period", 90))
    if "funding_rate" not in df.columns:
        return float("nan")
    raw = list(df["funding_rate"])
    f = []
    for x in raw:
        if x is None:
            f.append(float("nan"))
        else:
            f.append(float(x))
    t = len(f) - 1
    # the recent window: bars t-period+1 .. t
    recent = [f[t - k] for k in range(period)]
    for x in recent:
        if x != x:
            return float("nan")
    level = sum(recent) / period
    if base == "none":
        return -level * 10000.0
    # the prior base: bars t-base_period .. t-1, bar t left out
    prior = [f[t - k] for k in range(1, base_period + 1)]
    for x in prior:
        if x != x:
            return float("nan")
    p = sum(prior) / base_period
    return (p - level) * 10000.0
```

classing: {"information": "derivatives", "reading": "carry", "source_of_return": "carry", "direction": 0, "signal_form": "", "method": "one rule", "why": "the funding rate in basis points against its own prior average (bar t excluded), sign flipped: positive when funding sits below its usual level"}

refused: the table line must be one of: Regime measures, Directional components, Hedges and filters

## attempt 2

answer: built
class: FundingRateComponent
settings: {"period": 1, "base": "prior_mean", "base_period": 90}
reason: No component sets the funding rate against its own past average. `FundingRateComponent` already measures the same quantity (minus the funding rate in basis points) against a zero base, so this is that measure with its base as a new setting. `base` "prior_mean" subtracts minus the mean of the `base_period` rates before the recent window. The default "none" keeps today's output exactly.
table: Directional components
row: | `FundingRateComponent` | `period` (1), `base` ("none"), `base_period` (90) | `base` "none": −(mean of funding_rate over the last `period` rows, bar t included) x 10000. `base` "prior_mean": (mean(funding_rate[t-`period`-`base_period`+1 .. t-`period`]) − mean(funding_rate[t-`period`+1 .. t])) x 10000, the base being the `base_period` rows just before the recent window. With `period` 1, "prior_mean", `base_period` 90: (mean(funding_rate[t-90 .. t-1]) − funding_rate[t]) x 10000 | unbounded, signed. "none": contrarian, negative when funding is positive (longs pay). "prior_mean": 0 when the recent rate equals its prior average, positive and growing linearly as it sits below that average, negative above it | graded | basis points of the feed's rate (on the Kraken venue a rate per hour) | max(2, `period`) with "none"; max(2, `period` + `base_period`) with "prior_mean" (91 at the wished settings) | `funding_rate` only, carried forward between prints. A missing column, None or NaN among the rows read gives NaN. These settings raise when the component is built: `period` not an integer >= 1, `base` other than "none" or "prior_mean", `base_period` not an integer >= 1 | stateless. `base` "none" (default) is the original output, unchanged, and `base_period` is read only by "prior_mean". "prior_mean" is the funding gap from its own prior average. No config step subtracts one window's mean from another's, hence the setting. The two windows are adjacent and do not overlap, so bar t's rate cannot move its own base. Continuous in the rates. On 1d bars the wished settings give the 90-day mean of the daily-close hourly rate minus today's rate, in basis points. `negate` gives the reading that is positive above the average. No `scaling_factor`: scale it with transforms |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    The funding rate in basis points, sign flipped, against a base:

        recent = mean(funding_rate[t - period + 1 .. t])                          (bar t included)
        base = "none" (default):   raw_value = -recent x 10000
        base = "prior_mean":       prior = mean(funding_rate[t - period - base_period + 1 .. t - period])
                                   raw_value = (prior - recent) x 10000
        period 1, "prior_mean", base_period 90: (mean(funding_rate[t-90 .. t-1]) - funding_rate[t]) x 10000

    Range & sign: unbounded, signed. "none" is contrarian: it is negative when funding is positive.
    "prior_mean" is 0 when the recent rate equals its prior average, positive and growing linearly as the rate
    sits below that average, negative above it. The units are basis points of the feed's rate (per hour on the
    Kraken venue).
    Warm-up: max(2, period) rows with "none"; max(2, period + base_period) with "prior_mean".
    NaN: a missing `funding_rate` column, or a None or NaN among the rows read, gives NaN.
    Building the component raises for a period or base_period that is not an integer >= 1, or for a base other
    than "none" or "prior_mean".
    base "none" (default) is the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads only the `funding_rate` column of the last period (+ base_period) rows, up to
    and including bar t. The feed carries forward the last rate stamped before each bar's close.
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="FundingRate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 1)
        if isinstance(p, bool) or not isinstance(p, (int, np.integer, float)) or int(p) != p or int(p) < 1:
            raise ValueError(f"FundingRateComponent: period must be an integer >= 1, got {p!r}")
        self.period = int(p)
        b = self.parameters.get("base", "none")
        if b not in ("none", "prior_mean"):
            raise ValueError(f"FundingRateComponent: base must be 'none' or 'prior_mean', got {b!r}")
        self.base = b
        bp = self.parameters.get("base_period", 90)
        if isinstance(bp, bool) or not isinstance(bp, (int, np.integer, float)) or int(bp) != bp or int(bp) < 1:
            raise ValueError(f"FundingRateComponent: base_period must be an integer >= 1, got {bp!r}")
        self.base_period = int(bp)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        self.confidence = 1.0
        if "funding_rate" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {"error": "missing funding_rate"}
            return
        fr = pd.to_numeric(data["funding_rate"], errors="coerce").astype(float)
        n = len(fr)
        recent = fr.iloc[n - self.period:]
        if recent.isna().any():
            self._raw_value = float("nan")
            return
        recent_mean = float(recent.mean())
        if self.base == "none":
            self._raw_value = float(-recent_mean * 10000.0)
            self.debug_info = {"recent_mean": recent_mean}
            return
        prior = fr.iloc[n - self.period - self.base_period:n - self.period]
        if prior.isna().any():
            self._raw_value = float("nan")
            return
        prior_mean = float(prior.mean())
        self._raw_value = float((prior_mean - recent_mean) * 10000.0)
        self.debug_info = {"recent_mean": recent_mean, "prior_mean": prior_mean}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "prior_mean":
            return max(2, self.period + self.base_period)
        return max(2, self.period)
```

```python hand
def hand(df, params):
    period = int(params.get("period", 1))
    base = params.get("base", "none")
    base_period = int(params.get("base_period", 90))
    if "funding_rate" not in df.columns:
        return float("nan")
    raw = list(df["funding_rate"])
    vals = []
    for x in raw:
        if x is None:
            vals.append(float("nan"))
        else:
            try:
                vals.append(float(x))
            except (TypeError, ValueError):
                vals.append(float("nan"))
    t = len(vals) - 1
    recent = [vals[t - k] for k in range(period)]
    for x in recent:
        if x != x:
            return float("nan")
    recent_mean = sum(recent) / period
    if base == "none":
        return -recent_mean * 10000.0
    prior = [vals[t - period - k] for k in range(base_period)]
    for x in prior:
        if x != x:
            return float("nan")
    prior_mean = sum(prior) / base_period
    return (prior_mean - recent_mean) * 10000.0
```

classing: {"information": "derivatives", "reading": "carry", "source_of_return": "carry", "direction": 0, "signal_form": "", "method": "one rule", "why": "the funding rate's gap below its own prior mean (prior mean minus recent rate), in basis points"}

checks:
FundingRateComponent: every check passed
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:244: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
the bot's suite: = 1887 passed, 16 skipped, 76 deselected, 97582 warnings in 639.00s (0:10:38) ==
