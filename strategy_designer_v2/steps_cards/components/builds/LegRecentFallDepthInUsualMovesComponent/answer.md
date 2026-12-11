# LegRecentFallDepthInUsualMovesComponent: night20261210_c2b_run | 122-02.d1_concentrated-fall-of-real-size_1d | LegRecentFallTimesDepthInUsual3DayMoves

## attempt 1

answer: built
class: LegRecentFallDepthInUsualMovesComponent
settings: {"period": 60, "recent": 3, "window": 60}
reason: No component of the catalogue computes this product. `LegRecentFallShareComponent` gives only the share of the leg that came in the last `recent` bars. `LegFallSpeedInUsualMovesComponent` and `YouthWeightedDepthBelowHighComponent` scale the depth by a one-bar return std, not by the mean absolute `recent`-bar move, and weight it differently. So one new class computes the share times the depth below the closing high, counted in usual `recent`-bar moves.

table: Directional components
row: | `LegRecentFallDepthInUsualMovesComponent` | `period` (60), `recent` (3), `window` (60) | When close[t] < H: min(1, max(0, close[t-`recent`] − close[t]) / (H − close[t])) x ((H − close[t]) / H) / m, else 0. H = the highest of close[t-`period`+1 .. t], bar t included. m = mean over i = t-`window`+1 .. t of abs(close[i] / close[i-`recent`] − 1), the overlapping `recent`-bar returns ending at each of the last `window` bars, bar t included. 0 when m = 0. With `recent` < `period` it equals min(H − close[t], max(0, close[t-`recent`] − close[t])) / H / m | 0 and up, never negative; grows with a fall. With `recent` < `period` it is at most `window` (the product is at most abs(bar t's `recent`-bar return) / m, and that return is among those averaged in m). It is 0 at the window's closing high and 0 when the last `recent` bars did not fall. It grows as more of the leg came in the last `recent` bars and as the leg deepens in usual `recent`-bar moves. A tiny fall just off a fresh high reads near 0 | graded | usual `recent`-bar moves x share of the leg (0 to 1) | max(`period`, `recent` + 1, `window` + `recent`) (63) | Closes only (the last (warmup) rows). A NaN close among them gives NaN, whatever the gate, and so does a close not above 0 there (never on real bars). m = 0 gives 0 (never on real bars; the fall is then 0 too). These settings raise when the component is built: `period` not an integer >= 2, `recent` not an integer >= 1, `window` not an integer >= 1 | stateless. The share factor is `LegRecentFallShareComponent` (`period`, `recent`). The depth factor is −`DistanceFromHighComponent` (`period`, `source` "close", `exclude_current` 0) / 100 / `MeanAbsReturnComponent` (`period` = `recent`, `window`). No config step multiplies two components, hence the class. The value is continuous in the closes while the same high stays in the window. It jumps when the high leaves the window. On 1d bars the defaults give the share of the fall from the 60-day closing high that came in the last 3 days, times that fall in usual 3-day moves over 60 days. One-sided. No `scaling_factor`: scale it with transforms |

```python class
class LegRecentFallDepthInUsualMovesComponent(SubStrategyComponent):
    """
    The recent share of the leg down from the closing high, times the leg's depth in usual `recent`-bar moves:

        H     = max(close[t-period+1 .. t])                       (bar t included)
        m     = mean_{i = t-window+1 .. t} abs(close[i] / close[i-recent] - 1)
        when close[t] < H:
            share = min(1, max(0, close[t-recent] - close[t]) / (H - close[t]))
            depth = (H - close[t]) / H
            raw_value = share x depth / m         (0 when m = 0)
        otherwise raw_value = 0

    Range: 0 and up, never negative, and it grows with a fall. With recent < period it is at most `window`.
    It is 0 at the window's closing high and 0 when the last `recent` bars did not fall.
    Warm-up: max(period, recent + 1, window + recent) rows, bar t included (63 at the defaults).
    NaN: a NaN close among those rows gives NaN, and so does a close not above 0 there (never on real bars).
    m = 0 gives 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, recent + 1, window + recent)
    rows of data, which end at bar t (the last row); a close is known at its bar's close.
    """

    def __init__(self, name="LegRecentFallDepthInUsualMoves", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def as_int(key, default, low):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"LegRecentFallDepthInUsualMovesComponent: {key} must be an integer >= {low}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"LegRecentFallDepthInUsualMovesComponent: {key} must be an integer >= {low}, got {v!r}")
            if iv != v or iv < low:
                raise ValueError(f"LegRecentFallDepthInUsualMovesComponent: {key} must be an integer >= {low}, got {v!r}")
            return iv

        self.period = as_int("period", 60, 2)
        self.recent = as_int("recent", 3, 1)
        self.window = as_int("window", 60, 1)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        self.confidence = 1.0
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            return
        t = len(c) - 1
        H = float(c[t - self.period + 1:].max())
        ct = float(c[t])
        a = c[t - self.window + 1:t + 1]
        b = c[t - self.window + 1 - self.recent:t + 1 - self.recent]
        m = float(np.mean(np.abs(a / b - 1.0)))
        if not ct < H or not m > 0:
            self._raw_value = 0.0
            self.debug_info = {"high": H, "usual_move": m}
            return
        fall = max(0.0, float(c[t - self.recent]) - ct)
        share = min(1.0, fall / (H - ct))
        depth = (H - ct) / H
        self._raw_value = float(share * depth / m)
        self.debug_info = {"high": H, "share": share, "depth": depth, "usual_move": m}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.recent + 1, self.window + self.recent)
```

```python hand
def hand(df, params):
    period = int(params.get("period", 60))
    recent = int(params.get("recent", 3))
    window = int(params.get("window", 60))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(period, recent + 1, window + recent)
    rows = c[t - need + 1:]
    for x in rows:
        if x != x or not x > 0:
            return float("nan")
    # highest close of the last `period` bars, bar t included
    H = c[t]
    for k in range(period):
        if c[t - k] > H:
            H = c[t - k]
    # usual `recent`-bar move: mean absolute overlapping return over the last `window` bars
    total = 0.0
    for k in range(window):
        i = t - k
        total = total + abs(c[i] / c[i - recent] - 1.0)
    m = total / window
    if not c[t] < H:
        return 0.0
    if not m > 0:
        return 0.0
    leg = H - c[t]
    last_fall = c[t - recent] - c[t]
    if last_fall < 0:
        last_fall = 0.0
    share = last_fall / leg
    if share > 1.0:
        share = 1.0
    return share * (leg / H) / m
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "share of the fall from the closing high made in the last few bars, times that fall's depth in usual few-bar moves"}

checks:
LegRecentFallDepthInUsualMovesComponent: every check passed
the bot's suite: = 1834 passed, 16 skipped, 75 deselected, 97237 warnings in 435.16s (0:07:15) ==
