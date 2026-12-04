# ClimaxLowHoldMarginComponent: loop20261203b_r09_run | 107-02_climax-volume-quick-normalisation_1d | ClimaxLowHoldMargin

## attempt 1

answer: built
class: ClimaxLowHoldMarginComponent
settings: {"window": 4, "base_period": 20, "base": "percent"}
reason: No component measures how far the lows since a climax-volume bar have held above that bar's low. `ClimaxVolumeFadeComponent` and `LargestVolumeRatioInWindowComponent` pick the same climax bar, but they output the volume fade or the volume multiple, not a price margin. This is a different measure, so it is a new class. The wish's "or in usual moves" is a `base` setting ("usual_moves").

table: Directional components
row: | `ClimaxLowHoldMarginComponent` | `window` (4), `base_period` (20), `base` ("percent"), `vol_window` (20) | j = the bar c in t-`window` .. t-1 with the largest r(c) = volume[c] / mean(volume[c-`base_period`] .. volume[c-1]), the most recent one on a tie. M = min(low[j+1 .. t]), bar t included. `base` "percent": max(0, M − low[j]) / low[j] x 100. `base` "usual_moves": max(0, M − low[j]) / low[j] / m, where m = mean of abs(close[i] / close[i-1] − 1) over i = t-`vol_window`+1 .. t, bar t's included; 0 when m = 0 | 0 and up, unbounded above, never negative. It is 0 as soon as any low since the climax bar reaches or breaks low[j], bar t's low included. It grows as the lowest low since the climax sits further above the climax bar's low | graded | "percent": percent of the climax bar's low. "usual_moves": usual one-bar moves (mean absolute) | `window` + `base_period` + 1 (25); with "usual_moves", max(`window` + `base_period` + 1, `vol_window` + 1) | It reads volume (bars t-`window`-`base_period` .. t-1), low (bars j .. t) and, with "usual_moves", close (last `vol_window` + 1 rows). A NaN in any value read gives NaN. A base mean volume not above 0, a low[j] not above 0, or (with "usual_moves") a close not above 0 among those read gives NaN; none of these is seen on real bars. m = 0 gives 0 (never on real bars). These settings raise when the component is built: `window` < 1, `base_period` < 1, `base` other than "percent" or "usual_moves", `vol_window` < 1 | stateless. The climax bar is chosen as in `ClimaxVolumeFadeComponent`: each candidate's base excludes the candidate bar, the climax is never bar t, and there is no `multiple` gate (the window's heaviest bar always counts). The value is continuous in the lows while the same climax bar stays chosen: it reaches 0 where a low falls to low[j]. It jumps when the chosen bar changes or leaves the window. One-sided, a held-climax-low (support) reading. No `scaling_factor`: scale it with transforms |

```python class
class ClimaxLowHoldMarginComponent(SubStrategyComponent):
    """
    How far the lows since a climax-volume bar have held above that bar's low, on every bar:

        r(c) = volume[c] / mean(volume[c - base_period .. c - 1])      (each base excludes the candidate bar)
        j    = the bar c in t - window .. t - 1 with the largest r(c), the most recent one on a tie
        M    = min(low[j + 1 .. t])                                       (bar t included)
        d    = max(0, M - low[j]) / low[j]
        base = "percent" (default):  raw_value = d x 100
        base = "usual_moves":        raw_value = d / m,  m = mean(abs(close[i] / close[i-1] - 1)), i = t-vol_window+1 .. t
                                     (0 when m = 0)

    Range: 0 and up, unbounded above, never negative. It is 0 as soon as any low since the climax reaches or
    breaks low[j]. It grows as the lowest low since the climax sits further above the climax low.
    Warm-up: window + base_period + 1 rows ("percent"); max(that, vol_window + 1) with "usual_moves".
    NaN: a NaN volume in bars t-window-base_period .. t-1, a NaN low in bars j .. t, or (with "usual_moves") a NaN
    close in the last vol_window + 1 rows gives NaN. A base mean volume not above 0, a low[j] not above 0, or a
    close not above 0 among those read also gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads volume of bars t-window-base_period .. t-1, low of bars j .. t (j < t) and close
    of the last vol_window + 1 rows, all at or before bar t, the last row of data.
    """

    def __init__(self, name="ClimaxLowHoldMargin", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 4))
        if self.window < 1:
            raise ValueError(f"ClimaxLowHoldMarginComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 20))
        if self.base_period < 1:
            raise ValueError(f"ClimaxLowHoldMarginComponent: base_period must be >= 1, got {self.base_period}")
        self.base = self.parameters.get("base", "percent")
        if self.base not in ("percent", "usual_moves"):
            raise ValueError(f"ClimaxLowHoldMarginComponent: base must be 'percent' or 'usual_moves', got {self.base!r}")
        self.vol_window = int(self.parameters.get("vol_window", 20))
        if self.vol_window < 1:
            raise ValueError(f"ClimaxLowHoldMarginComponent: vol_window must be >= 1, got {self.vol_window}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        n = len(vol)
        t = n - 1
        K, B = self.window, self.base_period
        vwin = vol[t - K - B:t]
        if np.isnan(vwin).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        best_c, best_r = None, None
        for c in range(t - K, t):
            mean_b = float(np.mean(vol[c - B:c]))
            if not mean_b > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            r = float(vol[c]) / mean_b
            if best_r is None or r >= best_r:
                best_c, best_r = c, r
        j = best_c
        lows = low[j:t + 1]
        if np.isnan(lows).any() or not low[j] > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        lj = float(low[j])
        m_low = float(np.min(low[j + 1:t + 1]))
        d = max(0.0, m_low - lj) / lj
        if self.base == "percent":
            value = d * 100.0
        else:
            closes = data['close'].astype(float).to_numpy()[n - self.vol_window - 1:]
            if np.isnan(closes).any() or not (closes > 0).all():
                value = float("nan")
            else:
                m = float(np.mean(np.abs(closes[1:] / closes[:-1] - 1.0)))
                value = 0.0 if m == 0 else d / m
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'climax_bars_ago': t - j, 'climax_ratio': best_r, 'climax_low': lj, 'min_low_since': m_low}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        req = self.window + self.base_period + 1
        if self.base == "usual_moves":
            req = max(req, self.vol_window + 1)
        return req
```

```python hand
def hand(df, params):
    K = int(params.get("window", 4))
    B = int(params.get("base_period", 20))
    base = params.get("base", "percent")
    W = int(params.get("vol_window", 20))
    v = [float(x) for x in list(df["volume"])]
    lo = [float(x) for x in list(df["low"])]
    t = len(v) - 1
    # volumes of bars t-K-B .. t-1
    for i in range(t - K - B, t):
        if v[i] != v[i]:
            return float("nan")
    # the climax bar: largest volume over its own prior B-bar mean, most recent on a tie
    j = None
    best = None
    c = t - K
    while c <= t - 1:
        total = 0.0
        for i in range(c - B, c):
            total += v[i]
        avg = total / B
        if not avg > 0:
            return float("nan")
        ratio = v[c] / avg
        if best is None or ratio >= best:
            best = ratio
            j = c
        c += 1
    # lows of bars j .. t
    for i in range(j, t + 1):
        if lo[i] != lo[i]:
            return float("nan")
    if not lo[j] > 0:
        return float("nan")
    lowest = lo[j + 1]
    for i in range(j + 2, t + 1):
        if lo[i] < lowest:
            lowest = lo[i]
    margin = lowest - lo[j]
    if margin < 0:
        margin = 0.0
    frac = margin / lo[j]
    if base == "percent":
        return frac * 100.0
    cl = [float(x) for x in list(df["close"])]
    for i in range(t - W, t + 1):
        if cl[i] != cl[i] or not cl[i] > 0:
            return float("nan")
    s = 0.0
    for i in range(t - W + 1, t + 1):
        s += abs(cl[i] / cl[i - 1] - 1.0)
    m = s / W
    if m == 0:
        return 0.0
    return frac / m
```

classing: {"information": "price + volume", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "support and resistance", "method": "several rules combined", "why": "how far the lowest low since the window's heaviest-volume bar holds above that bar's low, 0 once broken"}

checks:
ClimaxLowHoldMarginComponent: every check passed
the bot's suite: = 1707 passed, 16 skipped, 75 deselected, 95636 warnings in 208.68s (0:03:28) ==
