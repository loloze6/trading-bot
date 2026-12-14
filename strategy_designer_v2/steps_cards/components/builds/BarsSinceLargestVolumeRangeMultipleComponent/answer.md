# BarsSinceLargestVolumeRangeMultipleComponent: night20261210_c1_run | 123-02_weakness-far-from-climax-continues_1d | ClimaxDayAgeComponent

## attempt 1

answer: built
class: BarsSinceLargestVolumeRangeMultipleComponent
settings: {"window": 60, "base_period": 90}
reason: No component gives the age of the window's heaviest-and-widest bar. `LargestVolumeTimesRangeRatioInWindowComponent` outputs the size of that bar, not its age; it exposes the age only in debug_info, and its bases exclude bar i, whereas the wish includes bar i. The age of the climax is a time, a different measure from its size, so it needs a new class.

table: Regime measures
row: | `BarsSinceLargestVolumeRangeMultipleComponent` | `window` (60), `base_period` (90) | t − j. j is the most recent bar i in t-`window`+1 .. t with the largest s(i) = (volume[i] / mean(volume[i-`base_period`+1 .. i])) x ((high[i] − low[i]) / mean(high[k] − low[k], k = i-`base_period`+1 .. i)). Each base includes bar i. The range factor is 0.0 when its mean is 0. At the defaults: t − j, with s(i) = volume[i] / mean(volume[i-89 .. i]) x (high[i] − low[i]) / mean(high[k] − low[k], k = i-89 .. i) over the last 60 bars | 0 to `window` − 1 (0 to 59), integers, never negative; no direction. It is 0 on the climax day and rises by one each day after it. It jumps to 0 when a bigger climax appears, and it jumps down when the climax leaves the window and an older-in-window bar takes over | regime measure | bars | `window` + `base_period` − 1 (149) | volume, high, low (last `window` + `base_period` − 1 rows). A NaN in any of them gives NaN. A volume base mean not above 0 gives NaN (never on real bars). A range base mean of 0 gives a range factor of 0.0 (never on real bars). These settings raise when the component is built: `window` not an integer >= 1, `base_period` not an integer >= 1 | stateless. Each factor is bounded by `base_period` because each base includes its own bar. The bar is chosen like the maximum of `LargestVolumeTimesRangeRatioInWindowComponent`, whose bases exclude bar i. It reads no close and no open, so it does not tell a selling climax from a buying one. Because it jumps, it belongs in regime rules. On 1d bars the defaults give the days since the largest (volume over its 90-day mean) x (range over its 90-day mean range) of the last 60 days. No `scaling_factor` |

```python class
class BarsSinceLargestVolumeRangeMultipleComponent(SubStrategyComponent):
    """
    Bars since the window's heaviest-and-widest bar, on every bar:

        for i = t-window+1 .. t:
            s(i) = volume[i] / mean(volume[i-base_period+1 .. i])
                   x (high[i] - low[i]) / mean(high[k] - low[k], k = i-base_period+1 .. i)
            (each base includes bar i; the range factor is 0.0 when its mean is 0)
        j = the most recent i with the largest s(i)
        raw_value = t - j

    Range: integers 0 .. window - 1, never negative, no direction. It is 0 on the climax bar and
    rises by one each bar after it. It jumps to 0 at a new larger climax, and it jumps down when
    the climax leaves the window.
    Warm-up: window + base_period - 1 rows (149 at the defaults), bar t included.
    NaN: a NaN volume, high or low among the rows read gives NaN. A volume base mean not above 0
    gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads only the volume, high and low of the last
    window + base_period - 1 rows, ending at bar t (the last row of data); no later row exists in data.
    """

    def __init__(self, name="BarsSinceClimax", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        w = self.parameters.get("window", 60)
        b = self.parameters.get("base_period", 90)
        for label, val in (("window", w), ("base_period", b)):
            if isinstance(val, bool):
                raise ValueError(f"BarsSinceLargestVolumeRangeMultipleComponent: {label} must be an integer >= 1, got {val!r}")
            try:
                iv = int(val)
            except (TypeError, ValueError):
                raise ValueError(f"BarsSinceLargestVolumeRangeMultipleComponent: {label} must be an integer >= 1, got {val!r}")
            if iv != val or iv < 1:
                raise ValueError(f"BarsSinceLargestVolumeRangeMultipleComponent: {label} must be an integer >= 1, got {val!r}")
        self.window = int(w)
        self.base_period = int(b)
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        vol = data['volume'].astype(float).to_numpy()[-need:]
        hi = data['high'].astype(float).to_numpy()[-need:]
        lo = data['low'].astype(float).to_numpy()[-need:]
        if np.isnan(vol).any() or np.isnan(hi).any() or np.isnan(lo).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rng = hi - lo
        B = self.base_period
        best_s = None
        best_i = None
        for i in range(B - 1, need):
            vm = float(vol[i - B + 1:i + 1].mean())
            if not vm > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rm = float(rng[i - B + 1:i + 1].mean())
            rf = float(rng[i] / rm) if rm > 0 else 0.0
            s = float(vol[i] / vm) * rf
            if best_s is None or s >= best_s:
                best_s = s
                best_i = i
        self._raw_value = float((need - 1) - best_i)
        self.confidence = 1.0
        self.debug_info = {'climax_size': best_s, 'bars_ago': self._raw_value}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.window + self.base_period - 1
```

```python hand
def hand(df, params):
    w = int(params.get("window", 60))
    b = int(params.get("base_period", 90))
    v = [float(x) for x in list(df["volume"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(v) - 1
    first = t - w - b + 2
    for k in range(first, t + 1):
        if v[k] != v[k] or h[k] != h[k] or l[k] != l[k]:
            return float("nan")
    best = None
    best_bar = None
    i = t - w + 1
    while i <= t:
        vs = 0.0
        rs = 0.0
        for k in range(i - b + 1, i + 1):
            vs = vs + v[k]
            rs = rs + (h[k] - l[k])
        vmean = vs / b
        rmean = rs / b
        if not vmean > 0:
            return float("nan")
        if rmean > 0:
            rfac = (h[i] - l[i]) / rmean
        else:
            rfac = 0.0
        size = (v[i] / vmean) * rfac
        if best is None or size >= best:
            best = size
            best_bar = i
        i = i + 1
    return float(t - best_bar)
```

classing: {"information": "price + volume", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "several rules combined", "why": "bars since the window's largest volume multiple x range multiple (each over its 90-bar mean including the bar)"}

checks:
BarsSinceLargestVolumeRangeMultipleComponent: every check passed
the bot's suite: = 1833 passed, 16 skipped, 75 deselected, 97237 warnings in 409.99s (0:06:49) ==
