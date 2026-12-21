# not built: n1218_funding_corrected_run | 133-05.g1_funding-below-own-norm-rises_1d | FundingRateZScoreComponent

## attempt 1

answer: built
class: FundingRateComponent
settings: {"period": 1, "base": "zscore", "base_window": 60}
reason: The wished z-score is the funding level measured against its own 60-row mean and swing. That is the measure `FundingRateComponent` already computes, against another base, which makes it a setting on that class. The transforms cannot give it exactly because their window and ddof are not this one. So the class is written again with a `base` setting whose default "none" keeps today's output.

table: Directional components
row: | `FundingRateComponent` | `period` (1), `base` ("none"), `base_window` (60) | x(i) = mean of funding_rate over rows i-`period`+1 .. i. `base` "none": -x(t) x 10000. `base` "zscore": -(x(t) − mean(x over the last `base_window` bars)) / std (ddof 1) of the same `base_window` values of x, bar t included; 0.0 when those values are all equal. With `period` 1, "zscore", `base_window` 60: -(funding_rate[t] − mean(funding_rate[t-59 .. t])) / std(funding_rate[t-59 .. t]) | "none": unbounded, signed, contrarian, negative when funding is positive. "zscore": signed, abs at most (`base_window` − 1) / sqrt(`base_window`) (7.62 at 60). It is positive when funding sits below its usual level, 0 at that level, and grows as funding falls further below it | graded | "none": basis points of the funding paid over one bar. "zscore": the funding's own standard deviations over the window | max(2, `period`) with "none" (2); max(2, `base_window` + `period` − 1) with "zscore" (60 at the wished settings) | `funding_rate` only (a feed), last (warmup) rows. A missing column, None or NaN among the rows read gives NaN. A window of identical values (funding often sat at exactly one rate for weeks) gives 0.0. These settings raise when the component is built: `period` not an integer >= 1, `base` other than "none" or "zscore", `base_window` not an integer >= 2 | stateless. `base` "none" (default) is the original output, unchanged, and `base_window` is read only by "zscore". "zscore" counts the funding level against its own past mean in its own swings. No config step gives this exact window and ddof, hence the setting. Continuous in the funding values. `negate` gives the funding-above-norm reading. No `scaling_factor`: scale it with transforms |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    Funding rate, sign flipped, on every bar:

        x(i) = mean(funding_rate[i - period + 1 .. i])                    (bar i included)
        base = "none" (default):  raw_value = -x(t) * 10000
        base = "zscore":          raw_value = -(x(t) - mean(X)) / std(X, ddof 1)
                                  X = x(t - base_window + 1) .. x(t)      (bar t included)
                                  raw_value = 0.0 when every value of X is equal (std 0)

    With period 1, base "zscore", base_window 60:
        -(funding_rate[t] - mean(funding_rate[t-59..t])) / std(funding_rate[t-59..t]).

    Range and sign: "none" is unbounded and signed, negative when funding is positive (longs pay), in basis
    points of the funding paid over one bar. "zscore" is signed, with abs at most
    (base_window - 1) / sqrt(base_window), 7.62 at 60. It is positive when funding sits below its usual level
    and grows as funding falls further below its window mean, in the window's own standard deviations.
    Warm-up: max(2, period) rows with "none" (the original), max(2, base_window + period - 1) with "zscore".
    NaN: a missing `funding_rate` column, or a None or NaN among the rows read, gives NaN.
    A window of identical values gives 0.0.

    WHY THIS CANNOT LEAK: it reads only the `funding_rate` column of the last (warm-up) rows up to and
    including bar t, the last row of data. A bar's funding is the funding paid over that bar, known at its close.

    Building raises for a period that is not an integer >= 1, a base other than "none" or "zscore", or a
    base_window that is not an integer >= 2.
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="Funding rate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 1)
        if isinstance(p, bool) or not isinstance(p, (int, np.integer, float)) or int(p) != p or int(p) < 1:
            raise ValueError(f"FundingRateComponent: period must be an integer >= 1, got {p!r}")
        self.period = int(p)
        self.base = self.parameters.get("base", "none")
        if self.base not in ("none", "zscore"):
            raise ValueError(f"FundingRateComponent: base must be 'none' or 'zscore', got {self.base!r}")
        bw = self.parameters.get("base_window", 60)
        if isinstance(bw, bool) or not isinstance(bw, (int, np.integer, float)) or int(bw) != bw or int(bw) < 2:
            raise ValueError(f"FundingRateComponent: base_window must be an integer >= 2, got {bw!r}")
        self.base_window = int(bw)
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
        need = self.get_required_periods()
        f = pd.to_numeric(data["funding_rate"].iloc[-need:], errors="coerce").astype(float).to_numpy()
        if self.base == "none":
            last = f[-self.period:]
            if np.isnan(last).any():
                self._raw_value = float("nan")
                return
            self._raw_value = float(-np.mean(last) * 10000.0)
            self.debug_info = {"funding_mean": float(np.mean(last))}
            return
        rows = f[-(self.base_window + self.period - 1):]
        if np.isnan(rows).any():
            self._raw_value = float("nan")
            return
        x = np.array([np.mean(rows[k:k + self.period]) for k in range(self.base_window)])
        if x.max() == x.min():
            self._raw_value = 0.0
            self.debug_info = {"x": float(x[-1]), "flat_window": True}
            return
        m = float(np.mean(x))
        s = float(np.std(x, ddof=1))
        if not s > 0:
            self._raw_value = 0.0
            return
        self._raw_value = float(-(x[-1] - m) / s)
        self.debug_info = {"x": float(x[-1]), "mean": m, "std": s}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "zscore":
            return max(2, self.base_window + self.period - 1)
        return max(2, self.period)
```

```python hand
def hand(df, params):
    import math
    period = int(params.get("period", 1))
    base = params.get("base", "none")
    bw = int(params.get("base_window", 60))
    if "funding_rate" not in df.columns:
        return float("nan")
    raw = list(df["funding_rate"])
    vals = []
    for v in raw:
        if v is None:
            vals.append(float("nan"))
        else:
            vals.append(float(v))
    t = len(vals) - 1

    def avg(xs):
        tot = 0.0
        for a in xs:
            tot += a
        return tot / len(xs)

    if base == "none":
        win = [vals[t - k] for k in range(period)]
        for a in win:
            if a != a:
                return float("nan")
        return -avg(win) * 10000.0
    # the base_window values of x, oldest first: x(i) for i = t-bw+1 .. t
    xs = []
    for i in range(t - bw + 1, t + 1):
        win = [vals[i - k] for k in range(period)]
        for a in win:
            if a != a:
                return float("nan")
        xs.append(avg(list(reversed(win))))
    if max(xs) == min(xs):
        return 0.0
    m = avg(xs)
    ss = 0.0
    for a in xs:
        ss += (a - m) ** 2
    s = math.sqrt(ss / (len(xs) - 1))
    if not s > 0:
        return 0.0
    return -(xs[-1] - m) / s
```

classing: {"information": "derivatives", "reading": "carry", "source_of_return": "carry", "direction": 0, "signal_form": "", "method": "one rule", "why": "the funding rate against its own 60-bar mean in its own 60-bar standard deviations, sign flipped: positive when funding sits below its usual level"}

checks:
the standard checks:
FAIL real data {}: OCEANUSD: 524 of 2093 bars without a finite value once warm
FAIL real data {}: STORJUSD: 91 of 2262 bars without a finite value once warm
FAIL real data {'period': 7}: OCEANUSD: 524 of 2088 bars without a finite value once warm
FAIL real data {'period': 7}: STORJUSD: 91 of 2257 bars without a finite value once warm
FAIL real data {'period': 24}: OCEANUSD: 524 of 2071 bars without a finite value once warm
FAIL real data {'period': 24}: STORJUSD: 91 of 2240 bars without a finite value once warm
FAIL real data {'period': 1, 'base': 'zscore', 'base_window': 60}: OCEANUSD: 524 of 2035 bars without a finite value once warm
FAIL real data {'period': 1, 'base': 'zscore', 'base_window': 60}: STORJUSD: 91 of 2204 bars without a finite value once warm
FundingRateComponent: 8 failure(s)
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay

## attempt 2

answer: built
class: FundingRateComponent
settings: {"form": "zscore", "z_window": 60, "period": 1}
reason: `FundingRateComponent` reads the same funding quantity but only gives its level against zero; scoring it against its own 60-row mean and swing is that measure on another base, so it is the same class with a new `form` setting and a `z_window`, its defaults keeping today's output. No config step gives exactly this window, ddof and sign, and a window flat up to rounding is pinned to 0 so the value stays finite and reproducible on real bars (long stretches of identical funding prints).

table: Feed-based components (non-OHLCV data)
row: | `FundingRateComponent` | `period` (1), `form` ("level"), `z_window` (60) | m(i) = mean of funding_rate over the `period` rows ending at row i, bar i included. `form` "level": −m(t) x 10000. `form` "zscore": −(m(t) − mean(m(t-`z_window`+1) .. m(t))) / std (ddof 1) of the same `z_window` values; 0 when that std is at most 1e-9 x the largest abs(m) of the window (a flat window up to rounding). With `period` 1, "zscore", `z_window` 60: −(funding_rate[t] − mean(funding_rate[t-59 .. t])) / std(funding_rate[t-59 .. t]) | "level": unbounded, signed, contrarian; negative when funding is positive. "zscore": signed, abs at most (`z_window` − 1)/sqrt(`z_window`) (7.62 at 60), because m(t) is in its own window; 0 at the window's mean, positive and growing as funding sits further below its usual level in its own swings, negative above it | graded | "level": basis points of the funding paid over one bar. "zscore": z-score (own standard deviations) | max(2, `period`) with "level" (2); max(2, `z_window` + `period` − 1) with "zscore" (60 at the wished settings) | `funding_rate` only (a feed). A missing column, None or NaN among the rows read (the last `period` rows; with "zscore" the last `z_window` + `period` − 1) gives NaN. A flat window gives 0.0. These settings raise when the component is built: `period` not an integer >= 1, `form` other than "level" or "zscore", `z_window` not an integer >= 2 | stateless. `form` "level" (default) is the original output, unchanged, and `z_window` is read only by "zscore". "zscore" counts how far the funding sits below its own recent mean, in its own swings. `zscore` and `standardise` act on the transform history, not on this fixed window with this ddof and sign, hence the setting. The x 10000 cancels in the z-score. On 1d bars the wished settings give how far today's funding sits below its 60-day mean, in 60-day standard deviations. `consumes_feeds` = ("funding_rate",). No `scaling_factor`: scale it with transforms |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    The funding rate, against zero or against its own recent level:

        m(i) = mean(funding_rate[i - period + 1 .. i])          (bar i included; period 1: funding_rate[i])
        form = "level" (default):  raw_value = -m(t) x 10000     (the original output, unchanged)
        form = "zscore":           raw_value = -(m(t) - mean(M)) / std(M, ddof 1),
                                   M = m(t - z_window + 1) .. m(t)  (z_window values, m(t) included)
                                   0.0 when std(M) <= 1e-9 x max(abs(M)) (a flat window up to rounding)

    With period 1, form "zscore", z_window 60:
    -(funding_rate[t] - mean(funding_rate[t-59..t])) / std(funding_rate[t-59..t]).

    Range and sign: "level" is unbounded and signed, negative when funding is positive (contrarian), in basis
    points of the funding paid over one bar. "zscore" is signed, with abs at most (z_window - 1) / sqrt(z_window)
    (7.62 at 60), because m(t) is in its own window. It is 0 at the window's mean, and positive and growing as
    funding sits further below its usual level, in its own standard deviations. Graded.
    Warm-up: max(2, period) with "level"; max(2, z_window + period - 1) with "zscore", bar t included.
    NaN: a missing `funding_rate` column, or a None/NaN among the rows read, gives NaN. A flat window gives 0.0.

    WHY THIS CANNOT LEAK: it reads only the `funding_rate` column of the rows up to and including bar t (the last
    row of data), at most the last z_window + period - 1 rows. The feed is attached to a bar only once it is paid
    and published.

    Building the component raises for a period that is not an integer >= 1, a form other than "level" or
    "zscore", or a z_window that is not an integer >= 2.
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="FundingRate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 1)
        if isinstance(p, bool) or not isinstance(p, (int, np.integer)) or int(p) < 1:
            try:
                pf = float(p)
            except (TypeError, ValueError):
                raise ValueError(f"FundingRateComponent: period must be an integer >= 1, got {p!r}")
            if isinstance(p, bool) or pf != int(pf) or int(pf) < 1:
                raise ValueError(f"FundingRateComponent: period must be an integer >= 1, got {p!r}")
            p = int(pf)
        self.period = int(p)
        self.form = self.parameters.get("form", "level")
        if self.form not in ("level", "zscore"):
            raise ValueError(f"FundingRateComponent: form must be 'level' or 'zscore', got {self.form!r}")
        zw = self.parameters.get("z_window", 60)
        try:
            zwf = float(zw)
        except (TypeError, ValueError):
            raise ValueError(f"FundingRateComponent: z_window must be an integer >= 2, got {zw!r}")
        if isinstance(zw, bool) or zwf != int(zwf) or int(zwf) < 2:
            raise ValueError(f"FundingRateComponent: z_window must be an integer >= 2, got {zw!r}")
        self.z_window = int(zwf)
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        self.confidence = 1.0
        if "funding_rate" not in data.columns:
            self._raw_value = float("nan")
            return
        vals = pd.to_numeric(data["funding_rate"], errors="coerce").to_numpy(dtype=float)
        p = self.period
        if self.form == "level":
            w = vals[-p:]
            if np.isnan(w).any():
                self._raw_value = float("nan")
                return
            self._raw_value = float(-np.mean(w) * 10000.0)
            self.debug_info = {"mean_funding": float(np.mean(w))}
            return
        n = self.z_window
        need = n + p - 1
        w = vals[-need:]
        if len(w) < need or np.isnan(w).any():
            self._raw_value = float("nan")
            return
        m = np.array([float(np.mean(w[i:i + p])) for i in range(n)], dtype=float)
        mu = float(np.mean(m))
        sd = float(np.std(m, ddof=1))
        scale = float(np.max(np.abs(m)))
        if not sd > 1e-9 * scale:
            self._raw_value = 0.0
        else:
            self._raw_value = float(-(m[-1] - mu) / sd)
        self.debug_info = {"current": float(m[-1]), "mean": mu, "std": sd}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.form == "zscore":
            return max(2, self.z_window + self.period - 1)
        return max(2, self.period)
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 1))
    form = params.get("form", "level")
    n = int(params.get("z_window", 60))
    if "funding_rate" not in df.columns:
        return float("nan")
    raw = list(df["funding_rate"])
    vals = []
    for x in raw:
        try:
            v = float(x)
        except (TypeError, ValueError):
            v = float("nan")
        vals.append(v)
    t = len(vals) - 1

    def mean_ending(i):
        total = 0.0
        for k in range(p):
            total = total + vals[i - k]
        return total / p

    if form == "level":
        for k in range(p):
            if vals[t - k] != vals[t - k]:
                return float("nan")
        return -mean_ending(t) * 10000.0

    need = n + p - 1
    for k in range(need):
        if vals[t - k] != vals[t - k]:
            return float("nan")
    m = []
    for j in range(n):
        m.append(mean_ending(t - (n - 1) + j))
    mu = sum(m) / n
    ss = 0.0
    for x in m:
        ss = ss + (x - mu) ** 2
    sd = math.sqrt(ss / (n - 1))
    biggest = max(abs(x) for x in m)
    if not sd > 1e-9 * biggest:
        return 0.0
    return -(m[-1] - mu) / sd
```

classing: {"information": "derivatives", "reading": "carry", "source_of_return": "carry", "direction": 0, "signal_form": "", "method": "one rule", "why": "how far the funding rate sits below its own 60-bar mean, in its own 60-bar standard deviations (positive when funding is unusually low)"}

refused: the table line must be one of: Regime measures, Directional components, Hedges and filters

## attempt 3

answer: built
class: FundingRateComponent
settings: {"period": 1, "form": "zscore", "window": 60}
reason: `FundingRateComponent` reads the same quantity, the funding rate, but only as a sign-flipped level. Its z-score against its own 60-row mean and swing is that measure on another base, so it becomes a `form` setting on the same class; the default "level" keeps today's output. No config step gives this exactly: the `zscore` transform's window and ddof are not this component's, so it cannot be relied on as exactly this measure.
table: Directional components
row: | `FundingRateComponent` | `period` (1), `form` ("level"), `window` (60) | x(i) = mean of funding_rate over rows i-`period`+1 .. i. `form` "level": −x(t) x 10000. `form` "zscore": −(x(t) − mean(x(t-`window`+1) .. x(t))) / std (ddof 1) of the same `window` values, 0.0 when that std is 0. With `period` 1, `window` 60, "zscore": −(funding_rate[t] − mean(funding_rate[t-59 .. t])) / std(funding_rate[t-59 .. t]) | "level": unbounded, signed; contrarian, negative when funding is positive. "zscore": signed, abs at most (`window` − 1) / sqrt(`window`) (7.62 at 60), because x(t) is in its own window. It is 0 at the usual level, positive and growing as funding sits further below its window mean, negative above it | graded | "level": basis points of the funding paid over one bar. "zscore": z-score (own `window`-row swings) | max(2, `period`) with "level" (2); max(2, `window` + `period` − 1) with "zscore" (60 at the wished settings) | `funding_rate` only (a feed). A missing column, None or NaN among the rows read gives NaN. With "zscore", a flat window (std 0) gives 0.0. These settings raise when the component is built: `period` not an integer >= 1, `form` other than "level" or "zscore", `window` not an integer >= 2 | stateless. `form` "level" (default) is the original output, unchanged, and `window` is read only by "zscore". "zscore" counts funding's distance from its own recent mean in its own recent swings. The mean and std include bar t. On 1d bars the wished settings give how far the day's funding sits below its 60-day mean, in 60-day standard deviations. `negate` gives the carry-with-the-crowd reading. No `scaling_factor`: scale it with transforms |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    Funding rate read for a coin, sign flipped (contrarian), as a level or as a z-score against its own past:

        x(i) = mean(funding_rate[i - period + 1 .. i])
        form = "level" (default):  raw_value = -x(t) x 10000           (the original output, unchanged)
        form = "zscore":           raw_value = -(x(t) - mean(X)) / std(X, ddof 1), X = x(t-window+1) .. x(t)
                                   raw_value = 0.0 when std(X) = 0

    With period 1, window 60, "zscore": -(funding_rate[t] - mean(funding_rate[t-59..t])) / std(funding_rate[t-59..t]).
    Range & sign: "level" is unbounded and signed: negative when funding is positive (longs pay).
    "zscore" is signed, with abs at most (window - 1) / sqrt(window), because x(t) is in its own window. It is 0 at
    the usual level, positive and growing as funding sits further below its window mean, negative above it.
    Graded.
    Warm-up: "level": max(2, period) rows. "zscore": max(2, window + period - 1) rows, bar t included.
    NaN: a missing funding_rate column, or a None/NaN among the rows read, gives NaN. With "zscore", a flat window
    (std 0) gives 0.0.
    Building raises for a period that is not an integer >= 1, a form other than "level" or "zscore", or a window
    that is not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the `funding_rate` column of the last rows of data, ending at bar t (the
    last row). A bar's funding is the funding paid over that bar, known at its close; a rate stamped at the bar's
    close belongs to the next bar.
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="Funding rate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 1)
        if isinstance(p, bool) or not isinstance(p, (int, np.integer)) or int(p) < 1:
            raise ValueError(f"FundingRateComponent: period must be an integer >= 1, got {p!r}")
        self.period = int(p)
        form = self.parameters.get("form", "level")
        if form not in ("level", "zscore"):
            raise ValueError(f"FundingRateComponent: form must be 'level' or 'zscore', got {form!r}")
        self.form = form
        w = self.parameters.get("window", 60)
        if isinstance(w, bool) or not isinstance(w, (int, np.integer)) or int(w) < 2:
            raise ValueError(f"FundingRateComponent: window must be an integer >= 2, got {w!r}")
        self.window = int(w)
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
        if self.form == "level":
            last = f.iloc[-self.period:].to_numpy()
            if np.isnan(last).any():
                self._raw_value = float("nan")
                return
            self._raw_value = float(-last.mean() * 10000.0)
            self.debug_info = {"mean_funding": float(last.mean())}
            return
        n = self.window + self.period - 1
        seg = f.iloc[-n:].to_numpy()
        if np.isnan(seg).any():
            self._raw_value = float("nan")
            return
        xs = np.array([seg[k:k + self.period].mean() for k in range(self.window)])
        m = float(xs.mean())
        s = float(xs.std(ddof=1))
        if not s > 0:
            self._raw_value = 0.0
        else:
            self._raw_value = float(-(xs[-1] - m) / s)
        self.debug_info = {"x_t": float(xs[-1]), "mean": m, "std": s}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.form == "zscore":
            return max(2, self.window + self.period - 1)
        return max(2, self.period)
```

```python hand
def hand(df, params):
    import math
    period = int(params.get("period", 1))
    form = params.get("form", "level")
    window = int(params.get("window", 60))
    if "funding_rate" not in df.columns:
        return float("nan")
    raw = list(df["funding_rate"])
    f = []
    for v in raw:
        if v is None:
            f.append(float("nan"))
        else:
            f.append(float(v))
    t = len(f) - 1

    def x_at(i):
        total = 0.0
        for j in range(i - period + 1, i + 1):
            if f[j] != f[j]:
                return float("nan")
            total += f[j]
        return total / period

    if form == "level":
        x = x_at(t)
        if x != x:
            return float("nan")
        return -x * 10000.0
    xs = []
    for i in range(t - window + 1, t + 1):
        x = x_at(i)
        if x != x:
            return float("nan")
        xs.append(x)
    m = sum(xs) / window
    var = 0.0
    for x in xs:
        var += (x - m) ** 2
    sd = math.sqrt(var / (window - 1))
    if not sd > 0:
        return 0.0
    return -(xs[-1] - m) / sd
```

classing: {"information": "derivatives", "reading": "carry", "source_of_return": "carry", "direction": 0, "signal_form": "", "method": "one rule", "why": "the funding rate's distance below its own 60-bar mean, in its own 60-bar standard deviations (sign flipped)"}

checks:
the standard checks:
FAIL real data {}: OCEANUSD: 524 of 2093 bars without a finite value once warm
FAIL real data {}: STORJUSD: 91 of 2262 bars without a finite value once warm
FAIL real data {'period': 7}: OCEANUSD: 524 of 2088 bars without a finite value once warm
FAIL real data {'period': 7}: STORJUSD: 91 of 2257 bars without a finite value once warm
FAIL real data {'period': 24}: OCEANUSD: 524 of 2071 bars without a finite value once warm
FAIL real data {'period': 24}: STORJUSD: 91 of 2240 bars without a finite value once warm
FAIL real data {'period': 1, 'form': 'zscore', 'window': 60}: OCEANUSD: 524 of 2035 bars without a finite value once warm
FAIL real data {'period': 1, 'form': 'zscore', 'window': 60}: STORJUSD: 91 of 2204 bars without a finite value once warm
FundingRateComponent: 8 failure(s)
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
/home/user/trading-bot/trading-bot/tests/component_harness.py:279: DeprecationWarning: The 'generic' unit for NumPy timedelta is deprecated, and will raise an error in the future. This includes implicit conversion of bare integers (e.g. `+ 1`).Please use a specific unit instead.
  shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
