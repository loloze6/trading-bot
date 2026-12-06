# PriorLowBarVolumeRatioComponent: loop20261203b_r07_run | 107-01_light-retest-heavy-low-shrink_1d | LowBarVolumeHeaviness

## attempt 1

answer: built
class: PriorLowBarVolumeRatioComponent
settings: {"period": 30, "volume_period": 30}
reason: No component reads the volume of the bar that made the prior low against that bar's own prior average. `PriorLowRetestVolumeShrinkComponent` compares volume[j] with volume[t], and `VolumeRatioComponent` measures only at bar t. One new class computes this measure, from the coin's own lows and volumes up to bar t.

table: Regime measures
row: | `PriorLowBarVolumeRatioComponent` | `period` (30), `volume_period` (30) | volume[j] / mean(volume[j-`volume_period`] .. volume[j-1]). j is the bar of L = min(low[t-`period`] .. low[t-1]), bar t excluded, the most recent one on a tie. The base is the `volume_period` bars before j, j excluded. At the defaults: volume[j] / mean(volume[j-30 .. j-1]), j = argmin of low[t-30 .. t-1] | above 0, unbounded above (the base excludes volume[j]), never negative; no direction; 1 when the low-making bar traded its usual volume, growing as it traded heavier | regime measure | dimensionless (ratio of volumes: the low bar's over its prior mean) | `period` + `volume_period` + 1 (61) | low (bars t-`period` .. t-1), volume (bar j and bars j-`volume_period` .. j-1). A NaN low in the window gives NaN. A NaN volume at j or in its base gives NaN. A base mean not above 0 gives NaN (never on real bars). These settings raise when the component is built: `period` not an integer >= 1, `volume_period` not an integer >= 1 | stateless. Bar t's own low cannot become the level, and bar t's volume is read only when j = t, which never happens. Continuous in the volumes. It jumps when the low bar j changes. Same j as `PriorLowRetestVolumeShrinkComponent` (`period`). On 1d bars the defaults give how heavy the prior 30-day low's day traded against the 30 days before it. For regime rules ("the low was made on heavy volume"). No `scaling_factor`: scale it with transforms |

```python class
class PriorLowBarVolumeRatioComponent(SubStrategyComponent):
    """
    Volume of the bar that made the prior low, against that bar's own usual volume:

        L = min(low[t-period] .. low[t-1])                 (bar t excluded)
        j = the bar of L in that window (the most recent one on a tie)
        raw_value = volume[j] / mean(volume[j-volume_period] .. volume[j-1])   (base excludes bar j)

    Range & sign: above 0 on real bars, unbounded above (the base excludes volume[j]), never negative.
    It has no direction: it is 1 when the low-making bar traded its usual volume, and it grows as that bar
    traded heavier.
    Warm-up: period + volume_period + 1 rows, bar t included. j can be as early as t-period, and its base then
    starts at t-period-volume_period.
    NaN: a NaN low in the window gives NaN. A NaN volume at j or in its base gives NaN. A base mean not above 0
    gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads low[t-period .. t-1] and volume[j-volume_period .. j], with j <= t-1. Every row
    it reads is at or before bar t (the last row of data), and each value is known at its bar's close.
    """

    def __init__(self, name="PriorLowBarVolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        vp = self.parameters.get("volume_period", 30)
        for label, val in (("period", p), ("volume_period", vp)):
            if isinstance(val, bool):
                raise ValueError(f"PriorLowBarVolumeRatioComponent: {label} must be an integer >= 1, got {val!r}")
            try:
                iv = int(val)
            except (TypeError, ValueError):
                raise ValueError(f"PriorLowBarVolumeRatioComponent: {label} must be an integer >= 1, got {val!r}")
            if iv != val or iv < 1:
                raise ValueError(f"PriorLowBarVolumeRatioComponent: {label} must be an integer >= 1, got {val!r}")
        self.period = int(p)
        self.volume_period = int(vp)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        lows = data['low'].astype(float).to_numpy()
        vols = data['volume'].astype(float).to_numpy()
        t = len(lows) - 1
        start = t - self.period
        win = lows[start:t]
        if np.isnan(win).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        m = win.min()
        idx = int(np.where(win == m)[0][-1])
        j = start + idx
        vj = vols[j]
        base = vols[j - self.volume_period:j]
        if np.isnan(vj) or np.isnan(base).any():
            self._raw_value = float("nan")
        else:
            den = float(base.mean())
            self._raw_value = float(vj / den) if den > 0 else float("nan")
        self.confidence = 1.0
        self.debug_info = {'low_bar_offset': t - j, 'prior_low': float(m), 'low_bar_volume': float(vj)}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.volume_period + 1
```

```python hand
def hand(df, params):
    period = int(params.get("period", 30))
    vp = int(params.get("volume_period", 30))
    lows = [float(x) for x in list(df["low"])]
    vols = [float(x) for x in list(df["volume"])]
    t = len(lows) - 1
    # prior low over bars t-period .. t-1; the most recent bar on a tie
    j = None
    best = None
    for i in range(t - period, t):
        x = lows[i]
        if x != x:
            return float("nan")
        if best is None or x <= best:
            best = x
            j = i
    vj = vols[j]
    if vj != vj:
        return float("nan")
    total = 0.0
    for i in range(j - vp, j):
        v = vols[i]
        if v != v:
            return float("nan")
        total = total + v
    mean = total / vp
    if not mean > 0:
        return float("nan")
    return vj / mean
```

classing: {"information": "price + volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "support and resistance", "method": "one rule", "why": "the volume of the bar that made the prior period-bar low, in multiples of that bar's prior mean volume"}

checks:
PriorLowBarVolumeRatioComponent: every check passed
the bot's suite: = 1706 passed, 16 skipped, 75 deselected, 95636 warnings in 155.02s (0:02:35) ==
