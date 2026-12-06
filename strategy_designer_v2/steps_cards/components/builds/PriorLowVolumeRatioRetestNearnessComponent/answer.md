# PriorLowVolumeRatioRetestNearnessComponent: loop20261203b_r07_run | 107-02_retest-volume-below-average-rebound_1d | HeavyVolumeLowRetestProximity

## attempt 1

answer: built
class: PriorLowVolumeRatioRetestNearnessComponent
settings: {"period": 30, "volume_period": 20, "band": 2.0}
reason: `PriorLowBarVolumeRatioComponent` gives the low bar's volume against the bars before it (bar j excluded), and `PriorLowRetestVolumeShrinkComponent` gives the dry-up of bar t against bar j. No component gives the low bar's heaviness (base ending at j, j included) times the close's nearness to that low under a band gate, so one new class computes this product.

table: Directional components
row: | `PriorLowVolumeRatioRetestNearnessComponent` | `period` (30), `volume_period` (20), `band` (2.0) | With L = min(low[t-`period`] .. low[t-1]) (bar t excluded) and j = the bar of that minimum (the most recent one on a tie): H x 1 / (1 + abs(close[t] − L) / L x 100) when close[t] >= L x (1 − `band` / 100), else 0, where H = volume[j] / mean(volume[j-`volume_period`+1 .. j]) (bar j included in its base). At the defaults: volume[j] / mean(volume[j-19 .. j]) / (1 + abs(close[t] − L) / L x 100), L = min(low[t-30 .. t-1]) | 0 to `volume_period` (0 to 20), never negative; no direction. H is above 0 and at most `volume_period` because the mean includes volume[j]; it is 1 when the low bar traded its usual volume. The nearness weight is above 0, up to 1, and is 1 with the close at L. The value is 0 when the close sits more than `band` percent below L. It grows as the low bar's volume gets heavier than usual and as the close nears L from either side | graded | dimensionless (ratio of volumes: the low bar's over its 20-bar mean including it, x proximity 0 to 1) | `period` + `volume_period` (50) | low (bars t-`period` .. t-1), close (bar t), volume (bars j-`volume_period`+1 .. j). A NaN low in the window, a NaN close[t], or a NaN volume in the base gives NaN, whatever the gate. An L not above 0 or a base mean not above 0 gives NaN (never on real bars). These settings raise when the component is built: `period` not an integer >= 1, `volume_period` not an integer >= 1, `band` not a finite number >= 0 | stateless. Bar t's own low cannot become the level, and bar t's volume is never read (j <= t-1). Same L and j as `PriorLowRetestVolumeShrinkComponent` and `PriorLowBarVolumeRatioComponent` (`period`). The difference from the latter is that its base excludes volume[j]; this one includes it, so H is bounded. Continuous in the volumes and in close[t] above the gate. The value jumps from H / (1 + `band`) to 0 where the close falls through L x (1 − `band` / 100), and it jumps when the low bar j changes. On 1d bars the defaults give how heavy the prior 30-day low's day traded against its 20-day mean volume, weighted by the close's nearness to that low. No `scaling_factor`: scale it with transforms |

```python class
class PriorLowVolumeRatioRetestNearnessComponent(SubStrategyComponent):
    """
    The heaviness of the prior low's volume, weighted by the close's nearness to that low, on every bar:

        L = min(low[t-period] .. low[t-1])            (bar t excluded)
        j = the bar of that minimum (the most recent one on a tie)
        H = volume[j] / mean(volume[j-volume_period+1 .. j])   (bar j included in its base)
        D = abs(close[t] - L) / L x 100
        raw_value = H x 1 / (1 + D)   when close[t] >= L x (1 - band / 100)
        raw_value = 0.0               otherwise

    Range and sign: 0 to volume_period, never negative, no direction. H is above 0 and at most volume_period
    (the mean includes volume[j]). The weight is above 0 and up to 1, and is 1 with the close at L.
    Warm-up: period + volume_period rows, bar t included (j can be t-period, whose base starts at
    t-period-volume_period+1).
    NaN: a NaN low in the window, a NaN close[t] or a NaN volume in the base gives NaN, whatever the gate.
    An L not above 0 or a base mean not above 0 gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads the lows of bars t-period .. t-1, the close of bar t (the last row of data)
    and the volumes of bars j-volume_period+1 .. j with j <= t-1; every row read is at or before bar t.
    """

    @staticmethod
    def _int_at_least_one(value, label):
        if isinstance(value, bool):
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: {label} must be an integer >= 1, got {value!r}")
        try:
            iv = int(value)
        except (TypeError, ValueError):
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: {label} must be an integer >= 1, got {value!r}")
        if iv != value or iv < 1:
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: {label} must be an integer >= 1, got {value!r}")
        return iv

    def __init__(self, name="PriorLowVolumeRatioRetestNearness", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = self._int_at_least_one(self.parameters.get("period", 30), "period")
        self.volume_period = self._int_at_least_one(self.parameters.get("volume_period", 20), "volume_period")
        band = self.parameters.get("band", 2.0)
        if isinstance(band, bool):
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: band must be a finite number >= 0, got {band!r}")
        try:
            band_f = float(band)
        except (TypeError, ValueError):
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: band must be a finite number >= 0, got {band!r}")
        if not np.isfinite(band_f) or band_f < 0:
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: band must be a finite number >= 0, got {band!r}")
        self.band = band_f
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        low = data['low'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        close_t = float(data['close'].astype(float).iloc[-1])
        start = n - 1 - self.period
        window = low[start:n - 1]
        if np.isnan(window).any() or np.isnan(close_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        level = float(window.min())
        pos = int(np.flatnonzero(window == level)[-1])
        j = start + pos
        base = vol[j - self.volume_period + 1:j + 1]
        if np.isnan(base).any() or not level > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        mean_base = float(base.mean())
        if not mean_base > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        heaviness = float(vol[j]) / mean_base
        dist = abs(close_t - level) / level * 100.0
        if close_t >= level * (1.0 - self.band / 100.0):
            self._raw_value = float(heaviness / (1.0 + dist))
        else:
            self._raw_value = 0.0
        self.confidence = 1.0
        self.debug_info = {'level': level, 'low_bar_offset': n - 1 - j, 'heaviness': heaviness,
                           'distance_pct': dist}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.volume_period
```

```python hand
def hand(df, params):
    period = int(params.get("period", 30))
    vp = int(params.get("volume_period", 20))
    band = float(params.get("band", 2.0))
    lows = [float(x) for x in list(df["low"])]
    closes = [float(x) for x in list(df["close"])]
    vols = [float(x) for x in list(df["volume"])]
    t = len(lows) - 1
    # prior low over bars t-period .. t-1
    for i in range(t - period, t):
        if lows[i] != lows[i]:
            return float("nan")
    c = closes[t]
    if c != c:
        return float("nan")
    level = lows[t - period]
    for i in range(t - period, t):
        if lows[i] < level:
            level = lows[i]
    j = None
    for i in range(t - period, t):
        if lows[i] == level:
            j = i  # keep the most recent
    # base volume: bars j-vp+1 .. j
    total = 0.0
    for k in range(j - vp + 1, j + 1):
        if vols[k] != vols[k]:
            return float("nan")
        total = total + vols[k]
    if not level > 0:
        return float("nan")
    mean_base = total / vp
    if not mean_base > 0:
        return float("nan")
    heavy = vols[j] / mean_base
    if c < level * (1.0 - band / 100.0):
        return 0.0
    d = abs(c - level) / level * 100.0
    return heavy * (1.0 / (1.0 + d))
```

classing: {"information": "price + volume", "reading": "level_nodir", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "support and resistance", "method": "several rules combined", "why": "the prior 30-bar low's bar volume over its 20-bar mean (low bar included), times the close's nearness to that low, 0 beyond a band below it"}

checks:
PriorLowVolumeRatioRetestNearnessComponent: every check passed
the bot's suite: = 1707 passed, 16 skipped, 75 deselected, 95636 warnings in 155.13s (0:02:35) ==
