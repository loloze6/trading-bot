# MeanBarRangeRatioComponent: night20261203_r03_run | 097-02_range-widening-precedes-decline_1d | MeanRelativeRangeRatio

## attempt 1

answer: built
class: MeanBarRangeRatioComponent
settings: {"long_period": 90, "short_period": 10, "range": "relative", "form": "expansion"}
reason: `MeanBarRangeRatioComponent` already measures recent mean bar range against its long mean, but only as long over short, on absolute ranges. No config step gives the reciprocal minus 1, and dividing each bar's range by its own close changes the output on real data. So the class is rebuilt with a `range` setting ("relative") and a `form` setting ("expansion" = Q / L − 1); its defaults ("absolute", "ratio") keep today's output exactly.

table: Regime measures
row: | `MeanBarRangeRatioComponent` | `long_period` (360), `short_period` (42), `range` ("absolute"), `form` ("ratio") | r(i) = high[i] − low[i] (`range` "absolute") or (high[i] − low[i]) / close[i] (`range` "relative"); L = mean r(i) over the last `long_period` bars, Q = the same mean over the last `short_period` bars, bar t included in both. `form` "ratio": L / Q. `form` "expansion": Q / L − 1. With `long_period` 90, `short_period` 10, "relative", "expansion": mean((high[i] − low[i]) / close[i], i = t-9 .. t) / mean((high[i] − low[i]) / close[i], i = t-89 .. t) − 1 | "ratio": `short_period`/`long_period` (0.117 at the defaults) and up, unbounded above, never negative; no direction; 1 when the recent bars are as wide as the long average, above 1 as they get quieter. "expansion": −1 to `long_period`/`short_period` − 1 (−1 to 8 at the wished settings), signed; 0 when the recent ranges equal the long average, rising continuously as they widen, negative as they shrink | regime measure | dimensionless ("ratio": ratio of mean bar ranges, long over short; "expansion": ratio short over long, minus 1) | `long_period` (360; 90 at the wished settings) | high, low (last `long_period` rows); with "relative" also close (last `long_period` rows). A NaN high, low (or close with "relative") among them gives NaN, and so does a close not above 0 with "relative" (never on real bars). "ratio": Q = 0 gives NaN (`short_period` zero-range bars in a row, never on real bars). "expansion": L = 0 gives NaN (never on real bars). These settings raise when the component is built: `short_period` < 1, `short_period` >= `long_period`, `range` other than "absolute" or "relative", `form` other than "ratio" or "expansion" | stateless; graded and continuous in the prices. `range` "absolute" with `form` "ratio" (the defaults) is the original output, unchanged. "relative" counts each bar's range in percent of its own close, so a price trend does not move the ratio. "expansion" is the reciprocal minus 1, which no config step gives (`negate` of the ratio is not it), hence the setting. The short window lies inside the long one. On 1d bars the wished settings give the last 10 days' mean relative range against the 90-day mean, minus 1. No `scaling_factor`: scale it with transforms |

```python class
class MeanBarRangeRatioComponent(SubStrategyComponent):
    """
    Mean bar range over a short window against the same mean over a long window, on every bar:

        r(i) = high[i] - low[i]                      (range "absolute", default)
        r(i) = (high[i] - low[i]) / close[i]         (range "relative")
        L = mean r(i) over i = t-long_period+1 .. t  (bar t included)
        Q = mean r(i) over i = t-short_period+1 .. t (bar t included)
        form "ratio" (default): raw_value = L / Q
        form "expansion":       raw_value = Q / L - 1

    Range & sign: "ratio" is short_period/long_period and up, unbounded above, never negative, no direction
    (1 at equal ranges, above 1 as recent bars get quieter). "expansion" is -1 to long_period/short_period - 1,
    signed: 0 when the recent ranges equal the long average, positive as they widen, negative as they shrink.
    The defaults (range "absolute", form "ratio") are the original output, unchanged.
    Warm-up: long_period rows, bar t included.
    NaN: a NaN high or low (or, with "relative", a NaN close or a close not above 0) in the last long_period rows
    gives NaN. "ratio" with Q = 0 and "expansion" with L = 0 give NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads only the high, low (and with "relative" the close) of the last long_period rows
    of data, ending at bar t, the last row; all are known at bar t's close.
    """

    def __init__(self, name="MeanBarRangeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.long_period = int(self.parameters.get("long_period", 360))
        self.short_period = int(self.parameters.get("short_period", 42))
        if self.short_period < 1:
            raise ValueError(f"MeanBarRangeRatioComponent: short_period must be >= 1, got {self.short_period}")
        if self.short_period >= self.long_period:
            raise ValueError("MeanBarRangeRatioComponent: short_period must be below long_period, got "
                             f"{self.short_period} and {self.long_period}")
        self.range_kind = self.parameters.get("range", "absolute")
        if self.range_kind not in ("absolute", "relative"):
            raise ValueError(f"MeanBarRangeRatioComponent: range must be 'absolute' or 'relative', got {self.range_kind!r}")
        self.form = self.parameters.get("form", "ratio")
        if self.form not in ("ratio", "expansion"):
            raise ValueError(f"MeanBarRangeRatioComponent: form must be 'ratio' or 'expansion', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.long_period
        hi = data["high"].astype(float).to_numpy()[-n:]
        lo = data["low"].astype(float).to_numpy()[-n:]
        r = hi - lo
        bad = bool(np.isnan(r).any())
        if not bad and self.range_kind == "relative":
            cl = data["close"].astype(float).to_numpy()[-n:]
            if np.isnan(cl).any() or not bool((cl > 0).all()):
                bad = True
            else:
                r = r / cl
        if bad:
            self._raw_value = float("nan")
        else:
            L = float(np.mean(r))
            Q = float(np.mean(r[-self.short_period:]))
            if self.form == "ratio":
                self._raw_value = float(L / Q) if Q > 0 else float("nan")
            else:
                self._raw_value = float(Q / L - 1.0) if L > 0 else float("nan")
            self.debug_info = {"long_mean": L, "short_mean": Q, "range": self.range_kind, "form": self.form}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.long_period
```

```python hand
def hand(df, params):
    lp = int(params.get("long_period", 360))
    sp = int(params.get("short_period", 42))
    kind = params.get("range", "absolute")
    form = params.get("form", "ratio")
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    t = len(h) - 1
    ranges = []
    for k in range(lp):
        i = t - k
        hi = h[i]
        lo = l[i]
        if hi != hi or lo != lo:
            return float("nan")
        width = hi - lo
        if kind == "relative":
            cl = c[i]
            if cl != cl or not cl > 0:
                return float("nan")
            width = width / cl
        ranges.append(width)  # ranges[0] is bar t, ranges[k] is bar t-k
    total_long = 0.0
    for x in ranges:
        total_long = total_long + x
    L = total_long / lp
    total_short = 0.0
    for k in range(sp):
        total_short = total_short + ranges[k]
    Q = total_short / sp
    if form == "expansion":
        if not L > 0:
            return float("nan")
        return Q / L - 1.0
    if not Q > 0:
        return float("nan")
    return L / Q
```

classing: {"information": "price", "reading": "agitation", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the recent mean bar range (optionally in percent of each close) against its long mean, as long over short or as short over long minus 1"}

checks:
MeanBarRangeRatioComponent: every check passed
the bot's suite: = 1694 passed, 16 skipped, 75 deselected, 95636 warnings in 135.20s (0:02:15) ==
