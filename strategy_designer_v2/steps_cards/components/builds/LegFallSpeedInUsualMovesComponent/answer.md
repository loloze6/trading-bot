# LegFallSpeedInUsualMovesComponent: night20261210_c2b_run | 122-03_fall-speed-rebound_1d | LegFallSpeedInUsualMovesComponent

## attempt 1

answer: built
class: LegFallSpeedInUsualMovesComponent
settings: {"period": 90, "vol_period": 30}
reason: No component divides the fall from the window's closing high by the bars since that high. `YouthWeightedDepthBelowHighComponent` weights the same depth by a linear youth weight (max_bars − k) / max_bars, not by 1 / k, and `LegRecentFallShareComponent` measures a share of the leg, so this speed of the leg down, in usual daily moves per bar, is a new measure.

table: Directional components
row: | `LegFallSpeedInUsualMovesComponent` | `period` (90), `vol_period` (30) | max(0, (H − close[t]) / H) / k / s when k > 0, else 0. H = the highest of close[t-`period`+1 .. t], bar t included. j is the bar of H, the most recent one on a tie, and k = t − j. s = std (ddof 1) of the `vol_period` one-bar returns close[i] / close[i-1] − 1, i = t-`vol_period`+1 .. t, bar t's included. The output is 0 when s = 0 | 0 and up, unbounded above, never negative; grows with a fall. It is 0 at a fresh closing high (k = 0). It grows as the close sinks further below the high in usual one-bar moves, and as the high is more recent (1 / k, k from 1 to `period` − 1) | graded | usual one-bar moves per bar | max(`period`, `vol_period` + 1) (90) | Closes only (the last max(`period`, `vol_period` + 1) rows). A NaN close among them gives NaN, and so does a close not above 0 there (never on real bars). s = 0 (a flat return window, never on real bars) gives 0. These settings raise when the component is built: `period` < 2, `vol_period` < 2 | Stateless. The depth factor is −`VolatilityScaledDistanceFromHighComponent` (`period`, `vol_period`, `source` "close", `exclude_current` 0, `base` "level"). Here it is divided by the leg's age k instead of being weighted by `YouthWeightedDepthBelowHighComponent`'s linear youth. It is continuous in close[t] while the same high stays j: it is 0 where the close regains H, and it is 0 at k = 0, where the depth is 0 too. It steps down as k grows by one each bar. It jumps when the high leaves the window and an older-in-window close becomes H. On 1d bars the defaults give the fall from the 90-day closing high, in usual 30-day daily moves, per day since that high. One-sided, a fast-leg-down reading. No `scaling_factor`: scale it with transforms |

```python class
class LegFallSpeedInUsualMovesComponent(SubStrategyComponent):
    """
    Speed of the leg down from the window's closing high, in usual one-bar moves per bar:

        H = max(close[t-period+1 .. t])            (bar t included)
        j = the bar of H, the most recent one on a tie; k = t - j
        s = std (ddof 1) of the vol_period one-bar returns close[i]/close[i-1] - 1, i = t-vol_period+1 .. t
        raw_value = max(0, (H - close[t]) / H) / k / s   when k > 0 and s > 0
        raw_value = 0.0                                   when k = 0 (fresh closing high) or s = 0

    Range: 0 and up, unbounded above, never negative; it grows with a fall: deeper below the high in usual
    moves, and a younger high (k = 1 .. period - 1). Graded and continuous in close[t] while j stays the same.
    It steps as k grows, and it jumps when the high leaves the window.
    Warm-up: max(period, vol_period + 1) rows, bar t included.
    NaN: a NaN close, or a close not above 0, among the last max(period, vol_period + 1) rows gives NaN.
    s = 0 (never on real bars) gives 0.0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, vol_period + 1) rows of
    data, the last of which is bar t; no later row is read.
    """

    def __init__(self, name="LegFallSpeed", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 90))
        self.vol_period = int(self.parameters.get("vol_period", 30))
        if self.period < 2:
            raise ValueError(f"LegFallSpeedInUsualMovesComponent: period must be >= 2, got {self.period}")
        if self.vol_period < 2:
            raise ValueError(f"LegFallSpeedInUsualMovesComponent: vol_period must be >= 2, got {self.vol_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        win = c[-self.period:]
        k = int(np.argmax(win[::-1]))  # bars back from t to the most recent highest close
        H = float(win[-1 - k])
        if k == 0:
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {"high": H, "bars_since_high": 0}
            return
        seg = c[-(self.vol_period + 1):]
        r = seg[1:] / seg[:-1] - 1.0
        s = float(np.std(r, ddof=1))
        if not s > 0:
            self._raw_value = 0.0
        else:
            depth = max(0.0, (H - float(c[-1])) / H)
            self._raw_value = float(depth / k / s)
        self.confidence = 1.0
        self.debug_info = {"high": H, "bars_since_high": k, "std": s}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.vol_period + 1)
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 90))
    vp = int(params.get("vol_period", 30))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(p, vp + 1)
    for i in range(t - need + 1, t + 1):
        x = c[i]
        if x != x or not x > 0:
            return float("nan")
    # the highest close of bars t-p+1 .. t; the most recent one on a tie
    H = None
    j = None
    for i in range(t - p + 1, t + 1):
        if H is None or c[i] >= H:
            H = c[i]
            j = i
    k = t - j
    if k == 0:
        return 0.0
    rets = []
    for i in range(t - vp + 1, t + 1):
        rets.append(c[i] / c[i - 1] - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var += (x - m) ** 2
    s = math.sqrt(var / (len(rets) - 1))
    if not s > 0:
        return 0.0
    depth = (H - c[t]) / H
    if depth < 0:
        depth = 0.0
    return depth / k / s
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "the fall from the window's closing high, in usual daily moves, per bar since that high: how fast the leg down came"}

checks:
LegFallSpeedInUsualMovesComponent: every check passed
the bot's suite: = 1833 passed, 16 skipped, 75 deselected, 97237 warnings in 430.52s (0:07:10) ==
