# FundingRateComponent: n1218_funding_corrected_run | 133-05.g1_funding-below-own-norm-rises_1d | FundingRateZScoreComponent

## attempt 1

answer: built
class: FundingRateComponent
settings: {"period": 1, "base_period": 60, "scale": "std", "exclude_current": 0}
reason: `FundingRateComponent` with `base_period` 60 and `scale` "std" computes this z-score of funding against its own norm, but its base and standard deviation always leave bar t out, while the wish puts bar t in both. Moving the window is a different base for the same measure, so it becomes a new setting `exclude_current` on that class. Its default of 1 keeps today's output, and 0 changes the value on every real bar.
table: Directional components
row: | `FundingRateComponent` | `period` (1), `base_period` (0), `scale` ("bp"), `exclude_current` (1) | m = mean of funding_rate over the last `period` rows, bar t included. `base_period` 0: −m x 10000. `base_period` > 0: B = funding_rate over bars t-`base_period` .. t-1 (`exclude_current` 1, bar t excluded) or t-`base_period`+1 .. t (`exclude_current` 0, bar t included); b = mean(B), d = m − b. `scale` "bp": −d x 10000. `scale` "std": −d / s, s = std (ddof 1) of B, 0.0 when s = 0. With `period` 1, `base_period` 60, "std", `exclude_current` 0: −(funding_rate[t] − mean(funding_rate[t-59 .. t])) / std(funding_rate[t-59 .. t]) | unbounded, signed. Contrarian: negative when funding is above its base (or positive, with `base_period` 0), positive below it, and 0 when the recent mean equals the base mean. With "std" and `exclude_current` 0, the window includes bar t, so at `period` 1 abs is at most (`base_period` − 1) / sqrt(`base_period`) (7.62 at 60) | graded | basis points of one bar's funding ("bp"), or base-window standard deviations ("std") | max(2, `period`) with `base_period` 0; max(2, `period`, `base_period` + `exclude_current`) otherwise (60 at the wished settings) | `funding_rate` only (a feed), over the last `period` rows and the base rows. A missing column, or a None or NaN among the rows read, gives NaN. s = 0 (a flat base) gives 0.0 with "std". These settings raise when the component is built: `period` not an integer >= 1, `base_period` not an integer >= 0, `exclude_current` not 0 or 1, `base_period` 1 with "std", `scale` other than "bp" or "std", `scale` "std" with `base_period` 0 | stateless. `exclude_current` 1 (default) is the original output, unchanged, with every setting. With 0, bar t's funding is part of its own norm and swing, which no config step gives, hence the setting. On 1d bars the wished settings give the day's funding against its 60-day mean, in 60-day standard deviations, sign flipped. `consumes_feeds` = ("funding_rate",). No `scaling_factor`: scale it with transforms |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    Funding against its own norm (contrarian sign), on every bar:

        m = mean(funding_rate[t - period + 1 .. t])                       (bar t included)
        base_period = 0:  raw_value = -m x 10000
        base_period > 0:
            exclude_current = 1 (default): B = funding_rate[t - base_period .. t - 1]   (bar t excluded)
            exclude_current = 0:           B = funding_rate[t - base_period + 1 .. t]   (bar t included)
            b = mean(B), d = m - b
            scale = "bp" (default): raw_value = -d x 10000
            scale = "std":          raw_value = -d / s, s = std (ddof 1) of B; 0.0 when s = 0

    With period 1, base_period 60, scale "std", exclude_current 0:
        -(funding_rate[t] - mean(funding_rate[t-59 .. t])) / std(funding_rate[t-59 .. t]).

    Range & sign: unbounded, signed. Positive when funding sits below its base (or below 0 with base_period 0),
    negative above it, 0 when the recent mean equals the base mean. With "std" and exclude_current 0 the window holds
    bar t, so with period 1 the size is at most (base_period - 1) / sqrt(base_period). Graded, continuous in the funding.
    The defaults, and exclude_current 1 with every other setting, give the original output, unchanged.
    Warm-up: max(2, period) with base_period 0; max(2, period, base_period + exclude_current) otherwise.

    NaN: a missing `funding_rate` column, or a None or NaN among the rows read, gives NaN. s = 0 gives 0.0 ("std").
    Building raises for period not an integer >= 1, base_period not an integer >= 0, exclude_current not 0 or 1,
    base_period 1 with "std", scale other than "bp" or "std", or scale "std" with base_period 0.

    WHY THIS CANNOT LEAK: it reads only the `funding_rate` column of the last max(period, base_period +
    exclude_current) rows of data, the last row being bar t; it never reads a row after bar t.
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="FundingRate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = self._int_param("period", 1, 1)
        self.base_period = self._int_param("base_period", 0, 0)
        self.exclude_current = self._int_param("exclude_current", 1, 0)
        if self.exclude_current not in (0, 1):
            raise ValueError(
                f"FundingRateComponent: exclude_current must be 0 or 1, got {self.exclude_current}")
        self.scale = self.parameters.get("scale", "bp")
        if self.scale not in ("bp", "std"):
            raise ValueError(f"FundingRateComponent: scale must be 'bp' or 'std', got {self.scale!r}")
        if self.scale == "std" and self.base_period == 0:
            raise ValueError("FundingRateComponent: scale 'std' needs base_period >= 2")
        if self.scale == "std" and self.base_period == 1:
            raise ValueError("FundingRateComponent: scale 'std' needs base_period >= 2, got 1")
        self._raw_value = 0.0

    def _int_param(self, key, default, minimum):
        v = self.parameters.get(key, default)
        if isinstance(v, bool):
            raise ValueError(f"FundingRateComponent: {key} must be an integer >= {minimum}, got {v!r}")
        try:
            iv = int(v)
        except (TypeError, ValueError):
            raise ValueError(f"FundingRateComponent: {key} must be an integer >= {minimum}, got {v!r}")
        if iv != v or iv < minimum:
            raise ValueError(f"FundingRateComponent: {key} must be an integer >= {minimum}, got {v!r}")
        return iv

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
        f = pd.to_numeric(data["funding_rate"], errors="coerce").astype(float).to_numpy()
        n = len(f)
        recent = f[n - self.period:]
        if np.isnan(recent).any():
            self._raw_value = float("nan")
            return
        m = float(np.mean(recent))
        if self.base_period == 0:
            self._raw_value = float(-m * 10000.0)
            self.debug_info = {"recent_mean": m}
            return
        stop = n - self.exclude_current
        base = f[stop - self.base_period:stop]
        if np.isnan(base).any():
            self._raw_value = float("nan")
            return
        b = float(np.mean(base))
        d = m - b
        if self.scale == "bp":
            self._raw_value = float(-d * 10000.0)
            s = float("nan")
        else:
            s = float(np.std(base, ddof=1))
            self._raw_value = 0.0 if not s > 0 else float(-d / s)
        self.debug_info = {"recent_mean": m, "base_mean": b, "base_std": s,
                           "exclude_current": self.exclude_current}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base_period == 0:
            return max(2, self.period)
        return max(2, self.period, self.base_period + self.exclude_current)
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 1))
    bp = int(params.get("base_period", 0))
    ex = int(params.get("exclude_current", 1))
    scale = params.get("scale", "bp")
    if "funding_rate" not in df.columns:
        return float("nan")
    raw = list(df["funding_rate"])
    f = []
    for x in raw:
        try:
            v = float(x)
        except (TypeError, ValueError):
            v = float("nan")
        f.append(v)
    t = len(f) - 1
    recent = [f[t - k] for k in range(p)]
    for x in recent:
        if x != x:
            return float("nan")
    m = sum(recent) / len(recent)
    if bp == 0:
        return -m * 10000.0
    # base: bp rows ending at bar t - ex
    base = [f[t - ex - k] for k in range(bp)]
    for x in base:
        if x != x:
            return float("nan")
    b = sum(base) / len(base)
    d = m - b
    if scale == "bp":
        return -d * 10000.0
    ss = 0.0
    for x in base:
        ss = ss + (x - b) * (x - b)
    s = math.sqrt(ss / (len(base) - 1))
    if not s > 0:
        return 0.0
    return -d / s
```

classing: {"information": "derivatives", "reading": "carry", "source_of_return": "carry", "direction": 0, "signal_form": "", "method": "one rule", "why": "the bar's funding against its mean over a base window (bar t optionally in it), sign flipped, in bp or in the base's standard deviations"}

checks:
real data {}: 97117 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 7}: 96877 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 24}: 96061 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 90}: 92845 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 60, 'scale': 'std', 'exclude_current': 0}: 94333 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
FundingRateComponent: every check passed
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:280: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
the bot's suite: = 2030 passed, 16 skipped, 76 deselected, 121880 warnings in 837.64s (0:13:57) =
