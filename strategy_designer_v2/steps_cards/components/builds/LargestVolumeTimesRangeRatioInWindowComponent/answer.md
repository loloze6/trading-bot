# LargestVolumeTimesRangeRatioInWindowComponent: night20261210_c1_run | 123-03_drawdown-without-climax-extends_1d | LargestVolumeRangeMultipleInWindow

## attempt 1

answer: built
class: LargestVolumeTimesRangeRatioInWindowComponent
settings: {"window": 20, "base_period": 90, "bars": "down"}
reason: `LargestVolumeTimesRangeRatioInWindowComponent` (`window` 20, `base_period` 90) already computes the largest volume multiple times range multiple over the window, with each bar's 90-bar bases excluding that bar. It reads no close, so it cannot keep only down-close days. The wish's "biggest selling day" needs that value, and it changes the output on real bars. So the whole class is written again with a `bars` setting whose default "all" keeps today's output.

table: Regime measures
row: | `LargestVolumeTimesRangeRatioInWindowComponent` | `window` (20), `base_period` (90), `bars` ("all") | max over the candidate bars i of (volume[i] / mean(volume[i-`base_period`] .. volume[i-1])) x ((high[i] − low[i]) / mean(high[j] − low[j], j = i-`base_period` .. i-1)). Each bar's two bases exclude that bar, and the range factor is 0.0 when its base mean is 0. With `bars` "all", the candidates are every bar i in t-`window`+1 .. t. With `bars` "down", they are only the bars of that window with close[i] < close[i-1], and the output is 0.0 when the window holds no down-close bar. With `window` 20, `base_period` 90, "down": the largest (volume over its prior 90-day mean) x (range over its prior 90-day mean range) among the down-close days of the last 20 days | 0 and up, unbounded above, never negative; no direction. With "all" it is about 1 when the window's heaviest-and-widest bar is an ordinary bar. It grows continuously with the largest product of the volume multiple and the range multiple. With "down" the same holds over the down-close bars only (the biggest selling day), and it is 0 when no bar of the window closed down | regime measure | multiples of the prior mean volume x multiples of the prior mean bar range | `window` + `base_period` (110) | volume, high, low (last `window` + `base_period` rows); with "down" also close (last `window` + 1 rows). A NaN in any value read gives NaN. A volume base mean not above 0 gives NaN for any bar of the window (never on real bars). A range base mean of 0 gives a range factor of 0.0 (never on real bars). These settings raise when the component is built: `window` < 1, `base_period` < 1, `bars` other than "all" or "down" | stateless; graded and continuous in the prices and volumes (a maximum of continuous products). It steps down when the climax bar leaves the window. With "down" it also steps where a bar's close crosses its prior close, because that bar enters or leaves the candidates. A flat close is not a down close. `bars` "all" (default) is the original output, unchanged. "down" keeps only selling days, which no config step gives, hence the setting. The bar of the maximum is in debug_info as `bars_ago` (the most recent on a tie). With the range factor removed and "all" it would equal `LargestVolumeRatioInWindowComponent` (`window`, `base_period`). On 1d bars the wished settings give the largest (volume over its prior 90-day mean) x (range over its prior 90-day mean range) among the down-close days of the last 20 days. No `scaling_factor`: scale it with transforms |

```python class
class LargestVolumeTimesRangeRatioInWindowComponent(SubStrategyComponent):
    """
    The window's largest volume multiple times range multiple, on every bar:

        for a candidate bar i:
            V(i) = volume[i] / mean(volume[i-base_period] .. volume[i-1])        (bar i excluded)
            G(i) = (high[i] - low[i]) / mean(high[j] - low[j], j = i-base_period .. i-1)   (0.0 when that mean is 0)
            s(i) = V(i) x G(i)
        bars = "all" (default): candidates = every bar i in t-window+1 .. t
        bars = "down":          candidates = the bars i in t-window+1 .. t with close[i] < close[i-1]
        raw_value = max over the candidates of s(i); 0.0 with "down" when no candidate exists

    Range & sign: 0 and up, unbounded above, never negative; no direction. bars "all" is the original output,
    unchanged. bars "down" gives the biggest selling day of the window.
    Warm-up: window + base_period rows, bar t included.

    NaN: a NaN volume, high or low in the last window + base_period rows, or (with "down") a NaN close in the
    last window + 1 rows, gives NaN. A volume base mean not above 0 for any bar of the window gives NaN (never
    on real bars). A range base mean of 0 gives a range factor of 0.0.

    WHY THIS CANNOT LEAK: it reads volume, high and low of the last window + base_period rows, and (with "down")
    close of the last window + 1 rows, all at or before bar t, the last row of data.
    """

    def __init__(self, name="LargestVolumeTimesRangeRatioInWindow", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 20))
        if self.window < 1:
            raise ValueError(f"LargestVolumeTimesRangeRatioInWindowComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 90))
        if self.base_period < 1:
            raise ValueError(
                f"LargestVolumeTimesRangeRatioInWindowComponent: base_period must be >= 1, got {self.base_period}")
        self.bars = self.parameters.get("bars", "all")
        if self.bars not in ("all", "down"):
            raise ValueError(
                f"LargestVolumeTimesRangeRatioInWindowComponent: bars must be 'all' or 'down', got {self.bars!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        w = self.window
        b = self.base_period
        start = n - w - b
        vol = data['volume'].astype(float).to_numpy()[start:]
        hi = data['high'].astype(float).to_numpy()[start:]
        lo = data['low'].astype(float).to_numpy()[start:]
        self.confidence = 1.0
        if np.isnan(vol).any() or np.isnan(hi).any() or np.isnan(lo).any():
            self._raw_value = float("nan")
            return
        cl = None
        if self.bars == "down":
            cl = data['close'].astype(float).to_numpy()[start:]
            if np.isnan(cl[-(w + 1):]).any():
                self._raw_value = float("nan")
                return
        rng = hi - lo
        m = len(vol)
        best = None
        best_k = None
        for k in range(m - w, m):
            vbase = float(np.mean(vol[k - b:k]))
            if not vbase > 0:
                self._raw_value = float("nan")
                return
            rbase = float(np.mean(rng[k - b:k]))
            vr = vol[k] / vbase
            rr = rng[k] / rbase if rbase != 0 else 0.0
            if cl is not None and not cl[k] < cl[k - 1]:
                continue
            s = float(vr * rr)
            if best is None or s >= best:
                best = s
                best_k = k
        self._raw_value = float(best) if best is not None else 0.0
        self.debug_info = {'bars_ago': (m - 1 - best_k) if best_k is not None else None, 'bars': self.bars}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period
```

```python hand
def hand(df, params):
    w = int(params.get("window", 20))
    b = int(params.get("base_period", 90))
    mode = params.get("bars", "all")
    v = [float(x) for x in list(df["volume"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    t = len(v) - 1
    for i in range(t - w - b + 1, t + 1):
        if v[i] != v[i] or h[i] != h[i] or l[i] != l[i]:
            return float("nan")
    if mode == "down":
        for i in range(t - w, t + 1):
            if c[i] != c[i]:
                return float("nan")
    best = None
    for i in range(t - w + 1, t + 1):
        sv = 0.0
        sr = 0.0
        for j in range(i - b, i):
            sv = sv + v[j]
            sr = sr + (h[j] - l[j])
        mv = sv / b
        mr = sr / b
        if not mv > 0:
            return float("nan")
        vr = v[i] / mv
        rr = (h[i] - l[i]) / mr if mr != 0 else 0.0
        if mode == "down" and not (c[i] < c[i - 1]):
            continue
        s = vr * rr
        if best is None or s > best:
            best = s
    return best if best is not None else 0.0
```

classing: {"information": "price + volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "several rules combined", "why": "the largest volume multiple times range multiple (each over its prior 90-bar mean) among the down-close days of the last 20 bars: the size of the window's biggest selling day"}

checks:
LargestVolumeTimesRangeRatioInWindowComponent: every check passed
the bot's suite: = 1834 passed, 16 skipped, 75 deselected, 97237 warnings in 408.32s (0:06:48) ==
