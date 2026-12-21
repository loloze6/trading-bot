# not built: n1218_funding_corrected_run | 133-05.g2_extreme-funding-either-way-rises_1d | FundingRateDeviationZComponent

## attempt 1

answer: built
class: FundingRateComponent
settings: {"period": 1, "base_period": 60, "scale": "std", "exclude_current": 0, "form": "abs"}
reason: `FundingRateComponent` (`period` 1, `base_period` 60, `scale` "std", `exclude_current` 0) computes −(funding_rate[t] − mean) / std over funding_rate[t-59..t], which is the wished deviation with its sign. No config step gives an absolute value (`negate` and `clip` do not), so the class gets a new setting `form` with the values "signed" (default, today's output unchanged) and "abs".
table: Directional components
row: | `FundingRateComponent` | `period` (1), `base_period` (0), `scale` ("bp"), `exclude_current` (1), `form` ("signed") | m = mean of funding_rate over the last `period` rows, bar t included. `base_period` 0: v = −m x 10000. `base_period` > 0: B = funding_rate over bars t-`base_period` .. t-1 (`exclude_current` 1) or t-`base_period`+1 .. t (`exclude_current` 0); b = mean(B), d = m − b. `scale` "bp": v = −d x 10000. `scale` "std": v = −d / s, s = std (ddof 1) of B, v = 0.0 when s = 0. `form` "signed": v. `form` "abs": abs(v). With `period` 1, `base_period` 60, "std", `exclude_current` 0, "abs": abs(funding_rate[t] − mean(funding_rate[t-59 .. t])) / std(funding_rate[t-59 .. t]) | "signed": unbounded, signed, contrarian: negative when funding is above its base (or positive, with `base_period` 0), positive below it, 0 when the recent mean equals the base mean. "abs": 0 and up, never negative, no direction, 0 at the base and growing with the distance on either side. With "std" and `exclude_current` 0 at `period` 1, abs is at most (`base_period` − 1) / sqrt(`base_period`) (7.62 at 60) | graded | basis points of one bar's funding ("bp"), or base-window standard deviations ("std"); "abs": their absolute value | max(2, `period`) with `base_period` 0; max(2, `period`, `base_period` + `exclude_current`) otherwise (60 at the wished settings) | `funding_rate` only (a feed), over the last `period` rows and the base rows. A missing column, or a None or NaN among the rows read, gives NaN. s = 0 (a flat base) gives 0.0 with "std". These settings raise when the component is built: `period` not an integer >= 1, `base_period` not an integer >= 0, `exclude_current` not 0 or 1, `base_period` 1 with "std", `scale` other than "bp" or "std", `scale` "std" with `base_period` 0, `form` other than "signed" or "abs" | stateless. `form` "signed" (default) is the original output, unchanged, with every setting. "abs" is the size of the deviation whichever side it is on. No config step gives an absolute value, hence the setting. "abs" is continuous in the funding values. On 1d bars the wished settings give how far the day's funding sits from its 60-day mean, in 60-day standard deviations, on either side. `consumes_feeds` = ("funding_rate",). No `scaling_factor`: scale it with transforms |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    Funding against its own base, on every bar:

        m = mean(funding_rate over the last `period` rows), bar t included
        base_period = 0:  v = -m x 10000
        base_period > 0:  B = funding_rate[t-base_period .. t-1]    (exclude_current 1, default)
                          B = funding_rate[t-base_period+1 .. t]    (exclude_current 0)
                          d = m - mean(B)
                          scale "bp":  v = -d x 10000
                          scale "std": v = -d / s, s = std (ddof 1) of B; v = 0.0 when s = 0
        form "signed" (default): raw_value = v
        form "abs":              raw_value = abs(v)

    Range: "signed" is unbounded and signed, contrarian (negative when funding is above its base), 0 when
    the recent mean equals the base. "abs" is 0 and up, never negative, with no direction. With "std",
    exclude_current 0 and period 1, abs(v) <= (base_period - 1) / sqrt(base_period).
    Warm-up: max(2, period) with base_period 0; max(2, period, base_period + exclude_current) otherwise.
    NaN: a missing funding_rate column, or a None or NaN among the rows read, gives NaN. A flat base
    (s = 0) gives 0.0 with "std".
    form "signed" is the original output, unchanged, with every other setting.

    WHY THIS CANNOT LEAK: it reads only the `funding_rate` column of the rows up to and including bar t
    (the last row of data), over the last `period` rows and the base rows ending at t or t-1.
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="FundingRate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def as_int(key, default, low):
            x = self.parameters.get(key, default)
            if isinstance(x, bool):
                raise ValueError(f"FundingRateComponent: {key} must be an integer >= {low}, got {x!r}")
            try:
                xi = int(x)
            except (TypeError, ValueError):
                raise ValueError(f"FundingRateComponent: {key} must be an integer >= {low}, got {x!r}")
            if xi != x or xi < low:
                raise ValueError(f"FundingRateComponent: {key} must be an integer >= {low}, got {x!r}")
            return xi

        self.period = as_int("period", 1, 1)
        self.base_period = as_int("base_period", 0, 0)
        ex = as_int("exclude_current", 1, 0)
        if ex not in (0, 1):
            raise ValueError(f"FundingRateComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = ex
        self.scale = self.parameters.get("scale", "bp")
        if self.scale not in ("bp", "std"):
            raise ValueError(f"FundingRateComponent: scale must be 'bp' or 'std', got {self.scale!r}")
        if self.scale == "std" and self.base_period == 0:
            raise ValueError("FundingRateComponent: scale 'std' needs base_period > 0")
        if self.scale == "std" and self.base_period == 1:
            raise ValueError("FundingRateComponent: scale 'std' needs base_period >= 2")
        self.form = self.parameters.get("form", "signed")
        if self.form not in ("signed", "abs"):
            raise ValueError(f"FundingRateComponent: form must be 'signed' or 'abs', got {self.form!r}")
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
            return
        vals = pd.to_numeric(data["funding_rate"], errors="coerce").astype(float).to_numpy()
        n = len(vals)
        recent = vals[n - self.period:]
        if np.isnan(recent).any():
            self._raw_value = float("nan")
            return
        m = float(np.mean(recent))
        if self.base_period == 0:
            v = -m * 10000.0
            b = float("nan")
            s = float("nan")
        else:
            stop = n - self.exclude_current
            base = vals[stop - self.base_period:stop]
            if np.isnan(base).any():
                self._raw_value = float("nan")
                return
            b = float(np.mean(base))
            d = m - b
            s = float("nan")
            if self.scale == "bp":
                v = -d * 10000.0
            else:
                s = float(np.std(base, ddof=1))
                v = 0.0 if not s > 0 else -d / s
        if self.form == "abs":
            v = abs(v)
        self._raw_value = float(v)
        self.debug_info = {"recent_mean": m, "base_mean": b, "base_std": s, "form": self.form}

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
    form = params.get("form", "signed")
    if "funding_rate" not in df.columns:
        return float("nan")
    f = []
    for x in list(df["funding_rate"]):
        if x is None:
            f.append(float("nan"))
        else:
            f.append(float(x))
    t = len(f) - 1
    recent = [f[t - k] for k in range(p)]
    for x in recent:
        if x != x:
            return float("nan")
    m = sum(recent) / len(recent)
    if bp == 0:
        v = -m * 10000.0
    else:
        end = t - ex
        base = [f[end - k] for k in range(bp)]
        for x in base:
            if x != x:
                return float("nan")
        b = sum(base) / len(base)
        d = m - b
        if scale == "bp":
            v = -d * 10000.0
        else:
            ss = 0.0
            for x in base:
                ss = ss + (x - b) * (x - b)
            s = math.sqrt(ss / (len(base) - 1))
            v = 0.0 if not s > 0 else -d / s
    if form == "abs":
        v = abs(v)
    return v
```

classing: {"information": "derivatives", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "how far the bar's funding sits from its 60-day mean, in 60-day standard deviations, on either side (form=signed: carry, -1)"}

checks:
the standard checks:
real data {}: 97117 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 7}: 96877 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 24}: 96061 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 90}: 92845 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 60, 'scale': 'std', 'exclude_current': 0}: 94333 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 60, 'scale': 'std', 'exclude_current': 0, 'form': 'abs'}: 94333 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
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
Traceback (most recent call last):
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 429, in <module>
    main()
    ~~~~^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 419, in main
    fails += check_new_setting(old, cls, spec.SETTINGS[-1], old_params(old_text, spec.CLASS))
             ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 360, in check_new_setting
    a, b = values_on(old_cls, base, d), values_on(new_cls, params, d)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 291, in values_on
    c = cls(parameters=dict(params))
  File "old_strategy_components.py", line 1040, in __init__
ValueError: FundingRateComponent: scale 'std' needs base_period >= 2

## attempt 2

answer: built
class: FundingRateComponent
settings: {"period": 1, "base_period": 60, "scale": "std", "exclude_current": 0, "form": "abs"}
reason: `FundingRateComponent` (`period` 1, `base_period` 60, `scale` "std", `exclude_current` 0) computes −(funding_rate[t] − mean) / std over bars t-59 .. t, which is the wished deviation with its sign. No config step gives an absolute value, so the class gains a `form` setting: "signed" (the default) keeps today's output and "abs" gives its size.
table: Directional components
row: | `FundingRateComponent` | `period` (1), `base_period` (0), `scale` ("bp"), `exclude_current` (1), `form` ("signed") | m = mean of funding_rate over the last `period` rows, bar t included. `base_period` 0: v = −m x 10000. `base_period` > 0: B = funding_rate over bars t-`base_period` .. t-1 (`exclude_current` 1) or t-`base_period`+1 .. t (`exclude_current` 0); b = mean(B), d = m − b; `scale` "bp": v = −d x 10000; `scale` "std": v = −d / s, s = std (ddof 1) of B, v = 0.0 when s = 0. `form` "signed": v. `form` "abs": abs(v). With `period` 1, `base_period` 60, "std", `exclude_current` 0, "abs": abs(funding_rate[t] − mean(funding_rate[t-59 .. t])) / std(funding_rate[t-59 .. t]) | "signed": unbounded, signed, contrarian; negative when funding is above its base (or positive, with `base_period` 0), positive below it, 0 when the recent mean equals the base mean. "abs": 0 and up, never negative, no direction; 0 at the base mean, growing with the distance from it on either side. With "std", `exclude_current` 0 and `period` 1, abs is at most (`base_period` − 1) / sqrt(`base_period`) (7.62 at 60) | graded | basis points of one bar's funding ("bp") or base-window standard deviations ("std"); with "abs" their absolute value | max(2, `period`) with `base_period` 0; max(2, `period`, `base_period` + `exclude_current`) otherwise (60 at the wished settings) | `funding_rate` only (a feed), over the last `period` rows and the base rows. A missing column, or a None or NaN among the rows read, gives NaN. s = 0 (a flat base) gives 0.0 with "std". These settings raise when the component is built: `period` not an integer >= 1, `base_period` not an integer >= 0, `exclude_current` not 0 or 1, `scale` "std" with `base_period` below 2, `scale` other than "bp" or "std", `form` other than "signed" or "abs" | stateless. `form` "signed" (the default) is the original output, unchanged, with every setting. "abs" is the size of the deviation whatever its side. No config step gives an absolute value, hence the setting. On 1d bars the wished settings give how far the day's funding sits from its 60-day mean, in 60-day standard deviations, on either side. "abs" is continuous in the funding values. `consumes_feeds` = ("funding_rate",). No `scaling_factor`: scale it with transforms |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    Funding against its own base, on every bar:

        m = mean(funding_rate[t - period + 1 .. t])                 (bar t included)
        base_period = 0:  v = -m x 10000
        base_period > 0:  B = funding_rate[t - base_period .. t - 1]       (exclude_current 1, bar t excluded)
                          B = funding_rate[t - base_period + 1 .. t]       (exclude_current 0, bar t included)
                          d = m - mean(B)
                          scale "bp":  v = -d x 10000
                          scale "std": v = -d / s, s = std (ddof 1) of B; v = 0.0 when s = 0
        form "signed" (default): raw_value = v
        form "abs":              raw_value = abs(v)

    Range and sign: "signed" is unbounded and signed, contrarian (negative when funding is above its base). "abs"
    is 0 and up, never negative, with no direction: 0 at the base mean, and it grows with the distance from it on
    either side. With "std", exclude_current 0 and period 1, abs(v) is at most (base_period - 1) / sqrt(base_period).
    form "signed" is the original output, unchanged, with every setting.
    Warm-up: max(2, period) with base_period 0; max(2, period, base_period + exclude_current) otherwise.
    NaN: a missing funding_rate column, or a None or NaN among the rows read, gives NaN. A flat base (s = 0) gives
    0.0 with "std".

    WHY THIS CANNOT LEAK: it reads only the funding_rate column of the last max(period, base_period +
    exclude_current) rows, bar t included (the last row of data). The feed is merged so that a bar only holds
    funding known at its close.
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="Funding Rate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _as_int(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                v = int(v)
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"FundingRateComponent: {key} must be an integer, got {v!r}")
            if iv != v:
                raise ValueError(f"FundingRateComponent: {key} must be an integer, got {v!r}")
            return iv

        self.period = _as_int("period", 1)
        if self.period < 1:
            raise ValueError(f"FundingRateComponent: period must be >= 1, got {self.period}")
        self.base_period = _as_int("base_period", 0)
        if self.base_period < 0:
            raise ValueError(f"FundingRateComponent: base_period must be >= 0, got {self.base_period}")
        self.exclude_current = _as_int("exclude_current", 1)
        if self.exclude_current not in (0, 1):
            raise ValueError(f"FundingRateComponent: exclude_current must be 0 or 1, got {self.exclude_current}")
        self.scale = self.parameters.get("scale", "bp")
        if self.scale not in ("bp", "std"):
            raise ValueError(f"FundingRateComponent: scale must be 'bp' or 'std', got {self.scale!r}")
        if self.scale == "std" and self.base_period < 2:
            raise ValueError("FundingRateComponent: scale 'std' needs base_period >= 2")
        self.form = self.parameters.get("form", "signed")
        if self.form not in ("signed", "abs"):
            raise ValueError(f"FundingRateComponent: form must be 'signed' or 'abs', got {self.form!r}")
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
            return
        f = pd.to_numeric(data["funding_rate"], errors="coerce").astype(float)
        n = len(f)
        recent = f.iloc[n - self.period:]
        if recent.isna().any():
            self._raw_value = float("nan")
            return
        m = float(recent.mean())
        if self.base_period == 0:
            v = -m * 10000.0
        else:
            stop = n - self.exclude_current
            start = stop - self.base_period
            base = f.iloc[start:stop]
            if base.isna().any():
                self._raw_value = float("nan")
                return
            b = float(base.mean())
            d = m - b
            if self.scale == "bp":
                v = -d * 10000.0
            else:
                s = float(base.std(ddof=1))
                v = 0.0 if not s > 0 else -d / s
            self.debug_info = {"base_mean": b}
        if self.form == "abs":
            v = abs(v)
        self._raw_value = float(v)
        self.debug_info.update({"recent_mean": m, "form": self.form})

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
    scale = params.get("scale", "bp")
    ex = int(params.get("exclude_current", 1))
    form = params.get("form", "signed")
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

    def bad(x):
        return x != x

    recent = [f[t - k] for k in range(p)]
    for x in recent:
        if bad(x):
            return float("nan")
    m = sum(recent) / len(recent)
    if bp == 0:
        v = -m * 10000.0
    else:
        last = t - ex
        base = [f[last - k] for k in range(bp)]
        for x in base:
            if bad(x):
                return float("nan")
        b = sum(base) / len(base)
        d = m - b
        if scale == "bp":
            v = -d * 10000.0
        else:
            ss = 0.0
            for x in base:
                ss = ss + (x - b) * (x - b)
            s = math.sqrt(ss / (len(base) - 1))
            v = 0.0 if not s > 0 else -d / s
    if form == "abs":
        v = abs(v)
    return v
```

classing: {"information": "derivatives", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "how far the bar's funding sits from its 60-bar mean in that window's standard deviations, on either side (form=abs; form=signed: the contrarian signed z-score, direction -1)"}

checks:
the standard checks:
real data {}: 97117 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 7}: 96877 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 24}: 96061 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 90}: 92845 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 60, 'scale': 'std', 'exclude_current': 0}: 94333 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 60, 'scale': 'std', 'exclude_current': 0, 'form': 'abs'}: 94333 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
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
Traceback (most recent call last):
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 429, in <module>
    main()
    ~~~~^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 419, in main
    fails += check_new_setting(old, cls, spec.SETTINGS[-1], old_params(old_text, spec.CLASS))
             ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 360, in check_new_setting
    a, b = values_on(old_cls, base, d), values_on(new_cls, params, d)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 291, in values_on
    c = cls(parameters=dict(params))
  File "old_strategy_components.py", line 1040, in __init__
ValueError: FundingRateComponent: scale 'std' needs base_period >= 2

## attempt 3

answer: built
class: FundingRateComponent
settings: {"period": 1, "base_period": 60, "scale": "std", "exclude_current": 0, "form": "abs"}
reason: `FundingRateComponent` (`period` 1, `base_period` 60, `scale` "std", `exclude_current` 0) already gives −(funding_rate[t] − mean) / std over bars t-59 .. t. No config step gives its absolute value: `negate` and `clip` keep one side only. So the class is written again with a `form` setting. "signed" (the default) keeps today's output exactly, and "abs" gives the distance from the base on either side.

table: Directional components
row: | `FundingRateComponent` | `period` (1), `base_period` (0), `scale` ("bp"), `exclude_current` (1), `form` ("signed") | m = mean of funding_rate over the last `period` rows, bar t included. `base_period` 0: x = m x 10000. `base_period` > 0: B = funding_rate over bars t-`base_period` .. t-1 (`exclude_current` 1) or t-`base_period`+1 .. t (`exclude_current` 0), b = mean(B), d = m − b; `scale` "bp": x = d x 10000; `scale` "std": x = d / s, s = std (ddof 1) of B, x = 0.0 when s = 0. `form` "signed": −x. `form` "abs": abs(x). With `period` 1, `base_period` 60, "std", `exclude_current` 0, "abs": abs(funding_rate[t] − mean(funding_rate[t-59 .. t])) / std(funding_rate[t-59 .. t]) | "signed": unbounded, signed, contrarian; negative when funding is above its base (or positive, with `base_period` 0), positive below it, 0 when the recent mean equals the base mean. "abs": 0 and up, never negative, no direction; 0 at the base, growing with the distance from it on either side. With "std" and `exclude_current` 0 at `period` 1, the size is at most (`base_period` − 1) / sqrt(`base_period`) (7.62 at 60) | graded | basis points of one bar's funding ("bp"), or base-window standard deviations ("std") | max(2, `period`) with `base_period` 0; max(2, `period`, `base_period` + `exclude_current`) otherwise (60 at the wished settings) | `funding_rate` only (a feed), over the last `period` rows and the base rows. A missing column, or a None or NaN among the rows read, gives NaN. s = 0 (a flat base) gives 0.0 with "std". These settings raise when the component is built: `period` not an integer >= 1, `base_period` not an integer >= 0, `exclude_current` not 0 or 1, `scale` other than "bp" or "std", `scale` "std" with `base_period` below 2, `form` other than "signed" or "abs" | stateless. `form` "signed" (default) is the original output, unchanged, with every setting. "abs" drops the sign: how far funding sits from its norm, whichever way. No config step gives an absolute value, hence the setting. On 1d bars the wished settings give the day's funding's distance from its 60-day mean, in 60-day standard deviations. `consumes_feeds` = ("funding_rate",). No `scaling_factor`: scale it with transforms |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    Funding against its own base, on every bar:

        m = mean(funding_rate[t-period+1 .. t])                              (bar t included)
        base_period = 0:   x = m x 10000
        base_period > 0:   B = funding_rate[t-base_period .. t-1]   (exclude_current 1, default)
                           B = funding_rate[t-base_period+1 .. t]   (exclude_current 0)
                           d = m - mean(B)
                           scale "bp":  x = d x 10000
                           scale "std": x = d / s, s = std (ddof 1) of B; x = 0.0 when s = 0
        form "signed" (default): raw_value = -x   (contrarian, the original output, unchanged)
        form "abs":              raw_value = abs(x)

    Range & sign: "signed" is unbounded and signed, negative when funding is above its base. "abs" is 0 and up,
    with no direction: 0 at the base, growing with the distance from it on either side. With "std",
    exclude_current 0 and period 1, the size is at most (base_period - 1) / sqrt(base_period).
    Warm-up: max(2, period) with base_period 0; max(2, period, base_period + exclude_current) otherwise.
    NaN: a missing funding_rate column, or a None or NaN among the rows read, gives NaN.

    WHY THIS CANNOT LEAK: it reads only the funding_rate column of the rows up to and including bar t (the last row
    of data): the last period rows and the base_period rows ending at bar t (exclude_current 0) or t-1 (1).
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="Funding Rate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def as_int(key, default, minimum):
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

        self.period = as_int("period", 1, 1)
        self.base_period = as_int("base_period", 0, 0)
        ex = self.parameters.get("exclude_current", 1)
        if isinstance(ex, bool) or ex not in (0, 1):
            raise ValueError(f"FundingRateComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.scale = self.parameters.get("scale", "bp")
        if self.scale not in ("bp", "std"):
            raise ValueError(f"FundingRateComponent: scale must be 'bp' or 'std', got {self.scale!r}")
        if self.scale == "std" and self.base_period < 2:
            raise ValueError("FundingRateComponent: scale 'std' needs base_period >= 2")
        self.form = self.parameters.get("form", "signed")
        if self.form not in ("signed", "abs"):
            raise ValueError(f"FundingRateComponent: form must be 'signed' or 'abs', got {self.form!r}")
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
        f = pd.to_numeric(data["funding_rate"], errors="coerce").astype(float)
        n = len(f)
        recent = f.iloc[n - self.period:]
        if recent.isna().any():
            self._raw_value = float("nan")
            return
        m = float(recent.mean())
        if self.base_period == 0:
            x = m * 10000.0
            b = float("nan")
            s = float("nan")
        else:
            ex = self.exclude_current
            base = f.iloc[n - self.base_period - ex: n - ex]
            if base.isna().any():
                self._raw_value = float("nan")
                return
            b = float(base.mean())
            d = m - b
            s = float("nan")
            if self.scale == "bp":
                x = d * 10000.0
            else:
                s = float(base.std(ddof=1))
                x = d / s if s > 0 else 0.0
        self._raw_value = float(abs(x)) if self.form == "abs" else float(-x)
        self.debug_info = {"recent_mean": m, "base_mean": b, "base_std": s, "form": self.form}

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
    scale = params.get("scale", "bp")
    ex = int(params.get("exclude_current", 1))
    form = params.get("form", "signed")
    if "funding_rate" not in df.columns:
        return float("nan")
    vals = []
    for v in list(df["funding_rate"]):
        if v is None:
            vals.append(float("nan"))
        else:
            try:
                vals.append(float(v))
            except (TypeError, ValueError):
                vals.append(float("nan"))
    t = len(vals) - 1
    recent = [vals[t - k] for k in range(p)]
    for v in recent:
        if v != v:
            return float("nan")
    m = sum(recent) / p
    if bp == 0:
        x = m * 10000.0
    else:
        end = t - ex
        base = [vals[end - k] for k in range(bp)]
        for v in base:
            if v != v:
                return float("nan")
        b = sum(base) / bp
        d = m - b
        if scale == "bp":
            x = d * 10000.0
        else:
            ss = 0.0
            for v in base:
                ss += (v - b) ** 2
            s = math.sqrt(ss / (bp - 1))
            x = d / s if s > 0 else 0.0
    if form == "abs":
        return abs(x)
    return -x
```

classing: {"information": "derivatives", "reading": "carry", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "how far the day's funding sits from its 60-day mean, in 60-day standard deviations, on either side (form=abs:0; form=signed: carry, -1)"}

checks:
the standard checks:
real data {}: 97117 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 7}: 96877 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 24}: 96061 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 90}: 92845 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 60, 'scale': 'std', 'exclude_current': 0}: 94333 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
real data {'period': 1, 'base_period': 60, 'scale': 'std', 'exclude_current': 0, 'form': 'abs'}: 94333 bars checked on 66 coins, 615 with an input missing (no value allowed there: topic 77)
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
Traceback (most recent call last):
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 429, in <module>
    main()
    ~~~~^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 419, in main
    fails += check_new_setting(old, cls, spec.SETTINGS[-1], old_params(old_text, spec.CLASS))
             ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 360, in check_new_setting
    a, b = values_on(old_cls, base, d), values_on(new_cls, params, d)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 291, in values_on
    c = cls(parameters=dict(params))
  File "old_strategy_components.py", line 1040, in __init__
ValueError: FundingRateComponent: scale 'std' needs base_period >= 2
