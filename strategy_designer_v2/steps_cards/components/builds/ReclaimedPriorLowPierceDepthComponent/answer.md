# ReclaimedPriorLowPierceDepthComponent: loop20261203b_r01_run | 102-03_range-low-sweep-reclaim_1d | ReclaimedPriorLowPierceDepthInMeanRanges

## attempt 1

answer: built
class: ReclaimedPriorLowPierceDepthComponent
settings: {"period": 20, "base": "mean_bar_range"}
reason: `ReclaimedPriorLowPierceDepthComponent` already computes this measure, a pierce of the prior `period`-bar low reclaimed by the close, but only in percent of L. The same depth counted in mean prior bar ranges is the same measure against another base, so the class is rewritten with a `base` setting whose default "percent" keeps today's output exactly.

table: Directional components
row: | `ReclaimedPriorLowPierceDepthComponent` | `period` (30), `base` ("percent") | With L = min(low[t-`period`] .. low[t-1]) (bar t excluded), D = max(0, L − low[t]) when close[t] >= L, else 0. `base` "percent": D / L x 100. `base` "mean_bar_range": D / B, B = mean(high[i] − low[i]) over i = t-`period` .. t-1 (the same bars as L, bar t excluded), 0.0 when B = 0. With `period` 20 and "mean_bar_range": max(0, L − low[t]) / mean(high[i] − low[i], i = t-20 .. t-1) when close[t] >= L, L = min(low[t-20 .. t-1]) | "percent": 0 to below 100. "mean_bar_range": 0 and up, unbounded above (the base excludes bar t). Never negative; no direction. Both are 0 when bar t's low did not go under L or when the close stayed under L, and both grow linearly with the depth of the pierce | graded | "percent": percent of the prior low. "mean_bar_range": mean prior bar ranges | `period` + 1 (31; 21 at the wished settings) | low (bars t-`period` .. t), close (bar t); with "mean_bar_range" also high (bars t-`period` .. t-1). A NaN in any value read gives NaN, whatever the gate. An L not above 0 gives NaN (never on real bars). B = 0 gives 0.0 (`period` zero-range bars in a row, never on real bars). These settings raise when the component is built: `period` < 1, `base` other than "percent" or "mean_bar_range" | stateless. `base` "percent" (default) is the original output, unchanged. "mean_bar_range" counts the pierce in the prior bars' mean range, and no config step divides by a window's mean range, hence the setting. The prior low and the base exclude bar t, so bar t's own low or range cannot move them. The value is continuous in low[t] and jumps between 0 and the depth where close[t] crosses L. On 1d bars the wished settings give the depth of the day's sweep under the prior 20-day low, in prior 20-day mean daily ranges, on a day that closed back above that low. A pierce-and-reclaim (spring) reading, one-sided, a rebound reading. No `scaling_factor`: scale it with transforms |

```python class
class ReclaimedPriorLowPierceDepthComponent(SubStrategyComponent):
    """
    Depth of a reclaimed pierce of the prior low, on every bar:

        L = min(low[t-period] .. low[t-1])                    (bar t excluded)
        D = max(0, L - low[t]) when close[t] >= L, else 0
        base = "percent" (default):    raw_value = D / L x 100
        base = "mean_bar_range":       raw_value = D / B,
                                       B = mean(high[i] - low[i]), i = t-period .. t-1 (bar t excluded);
                                       0.0 when B = 0

    With period 20 and base "mean_bar_range": max(0, L - low[t]) / mean(high[i] - low[i], i = t-20 .. t-1)
    when close[t] >= L, L = min(low[t-20 .. t-1]); otherwise 0.
    Range: "percent" 0 to below 100; "mean_bar_range" 0 and up, unbounded above. Never negative, no direction.
    It is 0 when low[t] does not go under L or when the close stays under L, and it grows linearly with the
    depth of the pierce. base "percent" is the original output, unchanged.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN in any value read (low over bars t-period .. t, close[t], and with "mean_bar_range" high over
    bars t-period .. t-1) gives NaN, whatever the gate. An L not above 0 gives NaN (never on real bars).
    B = 0 gives 0.0 (never on real bars).

    WHY THIS CANNOT LEAK: it reads only the last period + 1 rows of data (bars t-period .. t, bar t being the
    last row): low of those rows, close of bar t, and high of bars t-period .. t-1; each is known at its bar's
    close.
    """

    def __init__(self, name="ReclaimedPriorLowPierceDepth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 30))
        if self.period < 1:
            raise ValueError(f"ReclaimedPriorLowPierceDepthComponent: period must be >= 1, got {self.period}")
        self.base = self.parameters.get("base", "percent")
        if self.base not in ("percent", "mean_bar_range"):
            raise ValueError(
                f"ReclaimedPriorLowPierceDepthComponent: base must be 'percent' or 'mean_bar_range', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        n = len(data)
        low = data["low"].astype(float).to_numpy()
        close = data["close"].astype(float).to_numpy()
        prior_low = low[n - 1 - p:n - 1]
        low_t = float(low[-1])
        close_t = float(close[-1])
        if np.isnan(prior_low).any() or np.isnan(low_t) or np.isnan(close_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        L = float(prior_low.min())
        if not L > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        B = None
        if self.base == "mean_bar_range":
            prior_high = data["high"].astype(float).to_numpy()[n - 1 - p:n - 1]
            if np.isnan(prior_high).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            B = float(np.mean(prior_high - prior_low))
        depth = max(0.0, L - low_t) if close_t >= L else 0.0
        if self.base == "percent":
            value = depth / L * 100.0
        else:
            value = depth / B if B > 0 else 0.0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"prior_low": L, "depth": depth, "base": self.base, "mean_bar_range": B}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    p = int(params.get("period", 30))
    base = params.get("base", "percent")
    lows = [float(x) for x in list(df["low"])]
    highs = [float(x) for x in list(df["high"])]
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    # prior bars t-p .. t-1
    prior_idx = [t - k for k in range(1, p + 1)]
    read = [lows[i] for i in prior_idx] + [lows[t], closes[t]]
    if base == "mean_bar_range":
        read = read + [highs[i] for i in prior_idx]
    for x in read:
        if x != x:
            return float("nan")
    L = lows[prior_idx[0]]
    for i in prior_idx:
        if lows[i] < L:
            L = lows[i]
    if not L > 0:
        return float("nan")
    if closes[t] >= L:
        depth = L - lows[t]
        if depth < 0:
            depth = 0.0
    else:
        depth = 0.0
    if base == "percent":
        return depth / L * 100.0
    total = 0.0
    for i in prior_idx:
        total = total + (highs[i] - lows[i])
    B = total / p
    if not B > 0:
        return 0.0
    return depth / B
```

classing: {"information": "price", "reading": "failed_break", "source_of_return": "reversal", "direction": -1, "signal_form": "failed breakout", "method": "one rule", "why": "depth of bar t's low under the prior period-bar low, counted in mean prior bar ranges (or percent of the low), on a bar whose close reclaimed that low; 0 otherwise"}

checks:
ReclaimedPriorLowPierceDepthComponent: every check passed
the bot's suite: = 1699 passed, 16 skipped, 75 deselected, 95636 warnings in 134.64s (0:02:14) ==
