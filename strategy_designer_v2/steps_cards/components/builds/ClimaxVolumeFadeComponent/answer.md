# ClimaxVolumeFadeComponent: loop20261203b_r09_run | 107-01_climax-volume-fade-rebound_1d | ClimaxVolumeFadeComponent

## attempt 1

answer: built
class: ClimaxVolumeFadeComponent
settings: {"window": 4, "base_period": 20, "multiple": 2.0}
reason: No component of the catalogue anchors on a volume-climax bar. `PullbackToAdvanceVolumeFadeComponent` anchors on the window's price high, and `DownStreakVolumeFadeComponent` anchors on a down-close streak. So the climax bar's volume against the mean volume since it, gated by the climax ratio and by the closes holding the climax bar's low, needs one new class.

table: Regime measures
row: | `ClimaxVolumeFadeComponent` | `window` (4), `base_period` (20), `multiple` (2.0) | c = the bar in t-`window` .. t-1 with the largest r(c) = volume[c] / mean(volume[c-`base_period` .. c-1]) (the most recent one on a tie). When r(c) >= `multiple` and min(close[c+1 .. t]) >= low[c]: max(0, ln(volume[c] / mean(volume[c+1 .. t]))). Otherwise 0 | 0 and up, unbounded above, never negative; no direction. It is 0 when no bar of the window reached `multiple` times its prior mean volume, when a close since the climax fell below the climax bar's low, or when volume since the climax is at or above the climax volume. It grows as volume since the climax shrinks | graded | natural log of a volume ratio (climax bar over the mean since it, clipped at 0) | `window` + `base_period` + 1 (25) | volume (last `window` + `base_period` + 1 rows), close (last `window` rows), low (bars t-`window` .. t-1). A NaN in any of those gives NaN, whatever the gates. A base mean not above 0, a climax volume not above 0 or a mean volume since the climax not above 0 gives NaN (never on real bars). These settings raise when the component is built: `window` < 1, `base_period` < 1, `multiple` not a finite number above 0 | stateless. Each candidate's base excludes the candidate bar, and the climax is never bar t, so bars c+1 .. t always hold at least one bar. It is continuous in the volumes while the same climax bar stays chosen and both gates hold. It jumps where a gate changes or the chosen bar changes. A tie close = low[c] holds. On 1d bars the wished settings give a climax day 1 to 4 days ago, at 2x its prior 20-day mean volume or more, whose low has held on closes since; the output is the log fade of volume from that day. No `scaling_factor`: scale it with transforms |

```python class
class ClimaxVolumeFadeComponent(SubStrategyComponent):
    """
    The fade of volume since a recent volume climax whose low has held, on every bar:

        for each candidate c in t-window .. t-1:
            r(c) = volume[c] / mean(volume[c-base_period .. c-1])     (the base excludes bar c)
        c = the candidate with the largest r(c), the most recent one on a tie
        gate = r(c) >= multiple  and  min(close[c+1 .. t]) >= low[c]
        raw_value = max(0, ln(volume[c] / mean(volume[c+1 .. t])))  when gate holds, else 0.0

    With the defaults (window 4, base_period 20, multiple 2.0) on 1d bars: a climax day 1 to 4 days ago, trading at
    least twice its prior 20-day mean volume, whose low no close has broken since. The output is the log of its
    volume over the mean volume since it, clipped at 0.
    Range: 0 and up, unbounded above, never negative; no direction. It grows as volume since the climax shrinks.
    Warm-up: window + base_period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads volume[t-window-base_period .. t], close[t-window+1 .. t] and low[t-window .. t-1],
    all rows up to and including bar t (the last row of data); nothing after bar t.

    NaN: a NaN in any of those values gives NaN, whatever the gates. A base mean not above 0, a climax volume not above
    0 or a mean volume since the climax not above 0 gives NaN (never on real bars).
    Building the component raises for a window below 1, a base_period below 1, or a multiple that is not a finite
    number above 0.
    """

    def __init__(self, name="ClimaxVolumeFade", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 4))
        if self.window < 1:
            raise ValueError(f"ClimaxVolumeFadeComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 20))
        if self.base_period < 1:
            raise ValueError(f"ClimaxVolumeFadeComponent: base_period must be >= 1, got {self.base_period}")
        try:
            mult = float(self.parameters.get("multiple", 2.0))
        except (TypeError, ValueError):
            raise ValueError("ClimaxVolumeFadeComponent: multiple must be a finite number above 0")
        if not np.isfinite(mult) or not mult > 0:
            raise ValueError(f"ClimaxVolumeFadeComponent: multiple must be a finite number above 0, got {mult}")
        self.multiple = mult
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        w, b = self.window, self.base_period
        t = len(vol) - 1
        self.confidence = 1.0
        if (np.isnan(vol[t - w - b:t + 1]).any() or np.isnan(close[t - w + 1:t + 1]).any()
                or np.isnan(low[t - w:t]).any()):
            self._raw_value = float("nan")
            return
        best_r = -np.inf
        c = None
        for cand in range(t - w, t):
            m = float(vol[cand - b:cand].mean())
            if not m > 0:
                self._raw_value = float("nan")
                return
            r = float(vol[cand]) / m
            if r >= best_r:
                best_r = r
                c = cand
        held = float(close[c + 1:t + 1].min()) >= float(low[c])
        if best_r >= self.multiple and held:
            after = float(vol[c + 1:t + 1].mean())
            if not after > 0 or not vol[c] > 0:
                self._raw_value = float("nan")
                return
            self._raw_value = float(max(0.0, np.log(float(vol[c]) / after)))
        else:
            self._raw_value = 0.0
        self.debug_info = {'climax_bar_offset': t - c, 'climax_ratio': best_r, 'low_held': held}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period + 1
```

```python hand
def hand(df, params):
    import math
    w = int(params.get("window", 4))
    b = int(params.get("base_period", 20))
    mult = float(params.get("multiple", 2.0))
    v = [float(x) for x in list(df["volume"])]
    cl = [float(x) for x in list(df["close"])]
    lo = [float(x) for x in list(df["low"])]
    t = len(v) - 1
    # every value read must be finite
    vals = v[t - w - b:t + 1] + cl[t - w + 1:t + 1] + lo[t - w:t]
    for x in vals:
        if x != x:
            return float("nan")

    def mean_of(xs):
        s = 0.0
        for x in xs:
            s += x
        return s / len(xs)

    # the climax: the largest volume over its own prior base_period-bar mean, latest wins a tie
    best = None
    best_c = None
    c = t - w
    while c <= t - 1:
        base = []
        k = 1
        while k <= b:
            base.append(v[c - k])
            k += 1
        m = mean_of(base)
        if not m > 0:
            return float("nan")
        r = v[c] / m
        if best is None or r >= best:
            best = r
            best_c = c
        c += 1
    c = best_c
    if best < mult:
        return 0.0
    lowest_close = cl[c + 1]
    for i in range(c + 1, t + 1):
        if cl[i] < lowest_close:
            lowest_close = cl[i]
    if lowest_close < lo[c]:
        return 0.0
    since = [v[i] for i in range(c + 1, t + 1)]
    a = mean_of(since)
    if not a > 0 or not v[c] > 0:
        return float("nan")
    x = math.log(v[c] / a)
    return x if x > 0 else 0.0
```

classing: {"information": "volume + price", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "several rules combined", "why": "log fade of volume since the largest prior-mean volume climax of the last few bars, gated by its climax multiple and by the closes holding the climax bar's low"}

checks:
ClimaxVolumeFadeComponent: every check passed
the bot's suite: = 1705 passed, 16 skipped, 75 deselected, 95636 warnings in 176.32s (0:02:56) ==
