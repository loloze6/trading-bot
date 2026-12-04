# LargestVolumeRatioInWindowComponent: loop20261203b_r09_run | 107-01_climax-volume-fade-rebound_1d | ClimaxVolumeMultiple

## attempt 1

answer: built
class: LargestVolumeRatioInWindowComponent
settings: {"window": 5, "base_period": 20}
reason: No component gives the largest volume[i] / mean(volume[i-20 .. i-1]) over the last five bars. `VolumeRatioComponent` reads one bar only. `ClimaxVolumeFadeComponent` uses that ratio only to pick a bar: it outputs a gated log fade, never bar t's own ratio, and nothing in the catalogue outputs the maximum. One new class computes the maximum of the per-bar volume multiple over the window, and it reports which bar holds that maximum in its debug info.

table: Regime measures
row: | `LargestVolumeRatioInWindowComponent` | `window` (5), `base_period` (20) | max over i = t-`window`+1 .. t of volume[i] / mean(volume[i-`base_period`] .. volume[i-1]); each bar's base excludes that bar. With the defaults: max over i = t-4 .. t of volume[i] / mean(volume[i-20 .. i-1]) | above 0, unbounded above (each base excludes its own bar), never negative; no direction. It is 1 when the heaviest bar of the window trades exactly its prior mean volume, and it grows continuously with the size of the window's largest volume multiple | regime measure | multiples of the prior `base_period`-bar mean volume | `window` + `base_period` (25) | volume only (last `window` + `base_period` rows). A NaN volume among them gives NaN. A base mean not above 0 gives NaN (never on real bars). These settings raise when the component is built: `window` < 1, `base_period` < 1 | stateless. It is continuous in the volumes (a maximum of continuous ratios). It steps down when the climax bar leaves the window. The bar of the maximum (the most recent one on a tie) is in debug_info as `bars_ago`. With `window` 1 it equals `VolumeRatioComponent` (`period` = `base_period`, `exclude_current` 1). It is not `ClimaxVolumeFadeComponent`, which never counts bar t as the climax and outputs the fade after the climax. On 1d bars the defaults give the largest daily volume of the last 5 days in multiples of its prior 20-day mean. No `scaling_factor`: scale it with transforms |

```python class
class LargestVolumeRatioInWindowComponent(SubStrategyComponent):
    """
    The largest volume multiple of the last `window` bars, each bar's volume against the mean of the
    `base_period` volumes before it:

        r(i) = volume[i] / mean(volume[i - base_period .. i - 1])     (the base excludes bar i)
        raw_value = max over i = t - window + 1 .. t of r(i)          (bar t included)

    With the defaults (window 5, base_period 20):
        max over i = t-4 .. t of volume[i] / mean(volume[i-20 .. i-1]).

    Range: above 0, unbounded above (each base excludes its own bar), never negative, no direction.
    It is 1 when the heaviest bar of the window trades exactly its prior mean volume, and it grows
    continuously with the largest volume multiple. The bar of the maximum (the most recent one on a tie)
    is reported in debug_info as `bars_ago`.
    Warm-up: window + base_period rows, bar t included.

    NaN: a NaN volume among the last window + base_period rows gives NaN. A base mean that is not
    above 0 also gives NaN (never on real bars). A missing `volume` column raises.
    Building the component raises for a window below 1 or a base_period below 1.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the last window + base_period rows of
    data, that is bars t-window-base_period+1 .. t, and bar t is the last row it is given.
    """

    def __init__(self, name="Largest volume ratio in window", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 5))
        if self.window < 1:
            raise ValueError(f"LargestVolumeRatioInWindowComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 20))
        if self.base_period < 1:
            raise ValueError(
                f"LargestVolumeRatioInWindowComponent: base_period must be >= 1, got {self.base_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        w = self.window
        b = self.base_period
        vol = data["volume"].astype(float).to_numpy()[-(w + b):]
        if np.isnan(vol).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        best = None
        best_k = None
        for k in range(w):
            i = b + k
            base_mean = float(np.mean(vol[i - b:i]))
            if not base_mean > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            r = float(vol[i] / base_mean)
            if best is None or r >= best:
                best = r
                best_k = k
        self._raw_value = float(best)
        self.confidence = 1.0
        self.debug_info = {"max_volume_ratio": best, "bars_ago": w - 1 - best_k}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period
```

```python hand
def hand(df, params):
    w = int(params.get("window", 5))
    b = int(params.get("base_period", 20))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    for j in range(t - w - b + 1, t + 1):
        if v[j] != v[j]:
            return float("nan")
    best = None
    for i in range(t - w + 1, t + 1):
        total = 0.0
        for j in range(i - b, i):
            total = total + v[j]
        mean = total / b
        if not mean > 0:
            return float("nan")
        r = v[i] / mean
        if best is None or r > best:
            best = r
    return best
```

classing: {"information": "volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the largest volume of the last window bars, each in multiples of the mean volume of the base_period bars before it"}

checks:
LargestVolumeRatioInWindowComponent: every check passed
the bot's suite: = 1706 passed, 16 skipped, 75 deselected, 95636 warnings in 181.51s (0:03:01) ==
