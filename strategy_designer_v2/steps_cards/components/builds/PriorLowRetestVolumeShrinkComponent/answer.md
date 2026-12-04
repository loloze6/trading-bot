# PriorLowRetestVolumeShrinkComponent: loop20261203b_r07_run | 107-01_light-retest-heavy-low-shrink_1d | LowRetestVolumeShrink

## attempt 1

answer: built
class: PriorLowRetestVolumeShrinkComponent
settings: {"period": 30, "band": 2.0}
reason: No catalogue component compares bar t's volume with the volume of the bar that set the prior low and weights that by how near the close is to the low. `SwingLowTouchNearnessComponent` and `ReclaimedPriorLowPierceDepthComponent` read no volume, and `VolumeRatioComponent` has no low-anchored base. The wish gives no `band`, so the class sets a default of 2.0 percent.

table: Directional components
row: | `PriorLowRetestVolumeShrinkComponent` | `period` (30), `band` (2.0) | With L = min(low[t-`period`] .. low[t-1]) (bar t excluded) and j = the bar of that minimum (the most recent one on a tie): max(0, ln(volume[j] / volume[t])) x 1 / (1 + abs(close[t] − L) / L x 100) when close[t] >= L x (1 − `band` / 100), else 0 | 0 and up, unbounded above, never negative; no direction. It is 0 when bar t trades at or above the low day's volume, and 0 when the close sits more than `band` percent below L. It grows as volume[t] shrinks against volume[j] and as the close nears L from either side. The nearness weight is above 0 and up to 1, and is 1 at the low | graded | natural log of a volume ratio (low day over bar t, clipped at 0) x proximity (0 to 1) | `period` + 1 (31) | low (bars t-`period` .. t-1), close (bar t), volume (bar j and bar t). A NaN low in the window, or a NaN close[t], volume[t] or volume[j], gives NaN, whatever the gate. An L, volume[j] or volume[t] not above 0 gives NaN (never on real bars). These settings raise when the component is built: `period` not an integer >= 1, `band` not a finite number >= 0 | stateless. The prior low excludes bar t, so bar t's own low cannot become the level. The high is not read. It is continuous in the volumes and in close[t] above the gate. It jumps from 1 / (1 + `band`) x shrink to 0 where the close falls through L x (1 − `band` / 100), and it jumps when the low bar j changes. On 1d bars the defaults give the volume dry-up of a retest of the prior 30-day low against that low day's volume, weighted by the close's nearness to the low. A light-retest (rebound) reading. No `scaling_factor`: scale it with transforms |

```python class
class PriorLowRetestVolumeShrinkComponent(SubStrategyComponent):
    """
    Volume shrink on a retest of the prior low, weighted by the nearness of the close to that low:

        L = min(low[t-period] .. low[t-1])               (bar t excluded)
        j = the bar of that minimum (the most recent one on a tie)
        shrink = max(0, ln(volume[j] / volume[t]))
        near   = 1 / (1 + abs(close[t] - L) / L x 100)
        raw_value = shrink x near   when close[t] >= L x (1 - band / 100)
        raw_value = 0.0             otherwise

    Range: 0 and up, unbounded above, never negative; no direction. It is 0 when bar t trades at or above the low
    day's volume, or when the close sits more than band percent below L. near is above 0 and up to 1 (1 at L).
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN low in the window, or a NaN close[t], volume[t] or volume[j], gives NaN, whatever the gate. An L,
    volume[j] or volume[t] not above 0 gives NaN (never on real bars).
    Building the component raises for a period that is not an integer >= 1, or a band that is not a finite number >= 0.

    WHY THIS CANNOT LEAK: it reads the low of bars t-period .. t-1, the close and volume of bar t and the volume of
    bar j (inside t-period .. t-1), all rows up to and including bar t, the last row of data.
    """

    def __init__(self, name="PriorLowRetestVolumeShrink", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        if isinstance(p, bool):
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        b = self.parameters.get("band", 2.0)
        try:
            b_f = float(b)
        except (TypeError, ValueError):
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: band must be a finite number >= 0, got {b!r}")
        if isinstance(b, bool) or not np.isfinite(b_f) or b_f < 0:
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: band must be a finite number >= 0, got {b!r}")
        self.band = b_f
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.period
        low = data['low'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        window = low[-n - 1:-1]
        c = float(close[-1])
        vt = float(vol[-1])
        if np.isnan(window).any() or np.isnan(c) or np.isnan(vt):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        L = float(np.min(window))
        k = n - 1 - int(np.argmin(window[::-1]))  # most recent bar on a tie
        vj = float(vol[-n - 1 + k])
        if np.isnan(vj) or not L > 0 or not vj > 0 or not vt > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if c < L * (1.0 - self.band / 100.0):
            value = 0.0
            shrink = float("nan")
            near = 0.0
        else:
            shrink = max(0.0, float(np.log(vj / vt)))
            near = 1.0 / (1.0 + abs(c - L) / L * 100.0)
            value = shrink * near
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'prior_low': L, 'low_bar_offset': n - k, 'low_volume': vj, 'volume': vt,
                           'shrink': shrink, 'nearness': near}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1
```

```python hand
def hand(df, params):
    import math
    n = int(params.get("period", 30))
    band = float(params.get("band", 2.0))
    lows = [float(x) for x in list(df["low"])]
    closes = [float(x) for x in list(df["close"])]
    vols = [float(x) for x in list(df["volume"])]
    t = len(closes) - 1
    c = closes[t]
    vt = vols[t]
    if c != c or vt != vt:
        return float("nan")
    # prior low over bars t-n .. t-1; the most recent bar wins a tie
    L = None
    j = None
    for i in range(t - n, t):
        x = lows[i]
        if x != x:
            return float("nan")
        if L is None or x <= L:
            L = x
            j = i
    vj = vols[j]
    if vj != vj:
        return float("nan")
    if not L > 0 or not vj > 0 or not vt > 0:
        return float("nan")
    if c < L * (1.0 - band / 100.0):
        return 0.0
    shrink = math.log(vj / vt)
    if shrink < 0:
        shrink = 0.0
    dist = abs(c - L) / L * 100.0
    return shrink * (1.0 / (1.0 + dist))
```

classing: {"information": "price + volume", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "support and resistance", "method": "several rules combined", "why": "the log shrink of bar t's volume against the volume of the prior 30-bar low's bar, times the close's nearness to that low, gated off more than band percent below it"}

checks:
PriorLowRetestVolumeShrinkComponent: every check passed
the bot's suite: = 1705 passed, 16 skipped, 75 deselected, 95636 warnings in 150.07s (0:02:30) ==
