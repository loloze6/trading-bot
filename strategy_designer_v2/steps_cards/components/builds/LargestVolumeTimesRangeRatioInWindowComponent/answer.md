# LargestVolumeTimesRangeRatioInWindowComponent: night20261210_c1_run | 123-01_weakness-without-climax-continues_1d | ClimaxWindowMax

## attempt 1

answer: built
class: LargestVolumeTimesRangeRatioInWindowComponent
settings: {"window": 20, "base_period": 90}
reason: `LargestVolumeRatioInWindowComponent` takes the window's largest volume multiple only. It has no range factor, and no component or config step multiplies each bar's volume multiple by its range multiple before taking the window's maximum. The measure is a product of two measures inside a maximum, so it needs its own class.

table: Regime measures
row: | `LargestVolumeTimesRangeRatioInWindowComponent` | `window` (20), `base_period` (90) | max over i = t-`window`+1 .. t of (volume[i] / mean(volume[i-`base_period`] .. volume[i-1])) x ((high[i] − low[i]) / mean(high[j] − low[j], j = i-`base_period` .. i-1)); each bar's two bases exclude that bar; the range factor is 0.0 when its base mean is 0 | 0 and up, unbounded above, never negative; no direction; about 1 when the window's heaviest-and-widest bar is an ordinary bar, growing continuously with the largest product of the volume multiple and the range multiple in the window | regime measure | multiples of the prior mean volume x multiples of the prior mean bar range | `window` + `base_period` (110) | volume, high, low (last `window` + `base_period` rows). A NaN in any of them gives NaN. A volume base mean not above 0 gives NaN (never on real bars). A range base mean of 0 gives a range factor of 0.0 (never on real bars). These settings raise when the component is built: `window` < 1, `base_period` < 1 | stateless; graded and continuous in the prices and volumes (a maximum of continuous products). It steps down when the climax bar leaves the window. It reads no close and no open, so it does not tell a selling day from a buying day. The bar of the maximum is in debug_info as `bars_ago`. With the range factor removed it would equal `LargestVolumeRatioInWindowComponent` (`window`, `base_period`). On 1d bars the defaults give the largest (volume over its prior 90-day mean) x (range over its prior 90-day mean range) among the last 20 days. No `scaling_factor`: scale it with transforms |

```python class
class LargestVolumeTimesRangeRatioInWindowComponent(SubStrategyComponent):
    """
    The window's largest product of a bar's volume multiple and range multiple, each against its own prior base:

        for i = t - window + 1 .. t:
            V(i) = volume[i] / mean(volume[i - base_period] .. volume[i - 1])          (bar i excluded)
            G(i) = (high[i] - low[i]) / mean(high[j] - low[j], j = i - base_period .. i - 1)
                   (bar i excluded; G(i) = 0.0 when that mean is 0)
        raw_value = max over i of V(i) x G(i)

    Range & sign: 0 and up, unbounded above (each base excludes its own bar), never negative; no direction.
    It is about 1 when the window's largest product comes from an ordinary bar, and it grows continuously with the
    heaviest, widest bar of the window.
    Warm-up: window + base_period rows, bar t included (the earliest base starts at bar t - window - base_period + 1).
    NaN: a NaN volume, high or low among the last window + base_period rows gives NaN. A volume base mean that is
    not above 0 gives NaN (never seen on real bars). A range base mean of 0 gives G = 0.0 (never seen on real bars).
    Building the component raises for window < 1 or base_period < 1.

    WHY THIS CANNOT LEAK: it reads only the volume, high and low of the last window + base_period rows of data,
    bar t (the last row) included; every value is known at its bar's close, and no later row exists in data.
    """

    def __init__(self, name="LargestVolumeTimesRangeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 20))
        self.base_period = int(self.parameters.get("base_period", 90))
        if self.window < 1:
            raise ValueError(f"LargestVolumeTimesRangeRatioInWindowComponent: window must be >= 1, got {self.window}")
        if self.base_period < 1:
            raise ValueError(
                f"LargestVolumeTimesRangeRatioInWindowComponent: base_period must be >= 1, got {self.base_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n_rows = self.get_required_periods()
        vol = data['volume'].astype(float).to_numpy()[-n_rows:]
        hi = data['high'].astype(float).to_numpy()[-n_rows:]
        lo = data['low'].astype(float).to_numpy()[-n_rows:]
        if np.isnan(vol).any() or np.isnan(hi).any() or np.isnan(lo).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rng = hi - lo
        n = len(vol)
        bp = self.base_period
        best = None
        best_k = None
        for k in range(self.window):
            i = n - 1 - k
            vbase = float(np.mean(vol[i - bp:i]))
            if not vbase > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rbase = float(np.mean(rng[i - bp:i]))
            g = float(rng[i] / rbase) if rbase != 0 else 0.0
            x = float(vol[i] / vbase) * g
            if best is None or x > best:
                best = x
                best_k = k
        self._raw_value = float(best)
        self.confidence = 1.0
        self.debug_info = {'bars_ago': best_k, 'window': self.window, 'base_period': bp}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period
```

```python hand
def hand(df, params):
    w = int(params.get("window", 20))
    bp = int(params.get("base_period", 90))
    v = [float(x) for x in list(df["volume"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(v) - 1
    first = t - w - bp + 1
    for idx in range(first, t + 1):
        if v[idx] != v[idx] or h[idx] != h[idx] or l[idx] != l[idx]:
            return float("nan")
    best = None
    for i in range(t - w + 1, t + 1):
        sv = 0.0
        sr = 0.0
        for j in range(i - bp, i):
            sv = sv + v[j]
            sr = sr + (h[j] - l[j])
        mv = sv / bp
        mr = sr / bp
        if not mv > 0:
            return float("nan")
        vr = v[i] / mv
        rr = (h[i] - l[i]) / mr if mr != 0 else 0.0
        x = vr * rr
        if best is None or x > best:
            best = x
    return best
```

classing: {"information": "price + volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "several rules combined", "why": "the 20-day window's largest product of a day's volume over its prior 90-day mean and its range over its prior 90-day mean range"}

checks:
LargestVolumeTimesRangeRatioInWindowComponent: every check passed
the bot's suite: = 1831 passed, 16 skipped, 75 deselected, 97237 warnings in 412.35s (0:06:52) ==
