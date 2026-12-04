# ClimaxVolumeNormalisationSpeedComponent: loop20261203b_r09_run | 107-02_climax-volume-quick-normalisation_1d | ClimaxVolumeFadeSpeed

## attempt 1

answer: built
class: ClimaxVolumeNormalisationSpeedComponent
settings: {"window": 4, "base_period": 20, "multiple": 2.0}
reason: No component measures how fast volume returns to its usual level after a climax. `ClimaxVolumeFadeComponent` and `ClimaxLowHoldMarginComponent` select the same climax bar j but output a log fade or a held-low margin, not a time back to the mean. One new class computes the bars from j until a volume first closes at or below its prior 20-day mean, and outputs 1 / (1 + d).

table: Regime measures
row: | `ClimaxVolumeNormalisationSpeedComponent` | `window` (4), `base_period` (20), `multiple` (2.0) | j = the bar c in t-`window` .. t-1 with the largest r(c) = volume[c] / mean(volume[c-`base_period`] .. volume[c-1]) (the most recent one on a tie). When r(j) >= `multiple`: d = the smallest k − j over k in j+1 .. t with volume[k] <= mean(volume[k-`base_period`] .. volume[k-1]), and the output is 1 / (1 + d). It is 0 when no such k exists yet, and 0 when r(j) < `multiple` | 0, or one of 1/(1+`window`) .. 1/2 (0.2 to 0.5 at the defaults); never negative; no direction. It is 1/2 when volume is back at or under its prior mean on the bar after the climax, and smaller the more bars the return took. It is 0 while volume has not returned, and 0 when no window bar reached `multiple` times its prior mean | regime measure | dimensionless (1 / (1 + bars to normalise)) | `window` + `base_period` + 1 (25) | volume only (bars t-`window`-`base_period` .. t). A NaN volume among them gives NaN, whatever the gates. A base mean not above 0 gives NaN (never on real bars). These settings raise when the component is built: `window` < 1, `base_period` < 1, `multiple` not a finite number above 0 | stateless. The climax bar is chosen exactly as in `ClimaxVolumeFadeComponent` (each base excludes its own bar, the climax is never bar t, `multiple` gate). Each later bar's 20-day mean also excludes that bar, so a heavy bar cannot raise its own base. The value steps in 1 / (1 + d) levels: it jumps from 0 to 1/(1+d) on the bar volume returns, and jumps when the chosen climax bar changes or leaves the window. For regime rules (a comparison with a level), not a forecast source. No `scaling_factor` |

```python class
class ClimaxVolumeNormalisationSpeedComponent(SubStrategyComponent):
    """
    How fast volume came back to its usual level after a recent volume climax, on bar t:

        r(c) = volume[c] / mean(volume[c-base_period] .. volume[c-1])        (each base excludes bar c)
        j    = argmax r(c) over c in t-window .. t-1                           (most recent on a tie; never bar t)
        if r(j) < multiple: raw_value = 0
        else:
            d = smallest k - j over k in j+1 .. t with
                volume[k] <= mean(volume[k-base_period] .. volume[k-1])
            raw_value = 1 / (1 + d), or 0 when no such k exists yet

    Range: 0, or one of 1/(1+window) .. 1/2; never negative; no direction. It is 1/2 when volume is back
    under its prior mean on the bar right after the climax. It is smaller the longer volume took to come
    back, and 0 while it has not come back or when no climax reached `multiple`.
    Warm-up: window + base_period + 1 rows, bar t included.
    NaN: a NaN volume in bars t-window-base_period .. t gives NaN, whatever the gates. A base mean not
    above 0 gives NaN (never on real bars).
    Building raises for window < 1, base_period < 1, multiple not a finite number above 0.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of rows t-window-base_period .. t (the last
    row of data is bar t). Each bar's base uses only the bars before it.
    """

    def __init__(self, name="ClimaxVolumeNormalisationSpeed", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 4))
        if self.window < 1:
            raise ValueError(f"ClimaxVolumeNormalisationSpeedComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 20))
        if self.base_period < 1:
            raise ValueError(
                f"ClimaxVolumeNormalisationSpeedComponent: base_period must be >= 1, got {self.base_period}")
        mult = self.parameters.get("multiple", 2.0)
        try:
            mult = float(mult)
        except (TypeError, ValueError):
            raise ValueError(f"ClimaxVolumeNormalisationSpeedComponent: multiple must be a number > 0, got {mult!r}")
        if not np.isfinite(mult) or not mult > 0:
            raise ValueError(f"ClimaxVolumeNormalisationSpeedComponent: multiple must be a number > 0, got {mult!r}")
        self.multiple = mult
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        n = len(vol)
        t = n - 1
        rows = vol[n - self.get_required_periods():]
        if np.isnan(rows).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        bp = self.base_period
        best_r = -np.inf
        j = None
        for c in range(t - self.window, t):
            m = float(np.mean(vol[c - bp:c]))
            if not m > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            r = vol[c] / m
            if r >= best_r:
                best_r = r
                j = c
        value = 0.0
        d = None
        if best_r >= self.multiple:
            for k in range(j + 1, t + 1):
                m = float(np.mean(vol[k - bp:k]))
                if not m > 0:
                    self._raw_value = float("nan")
                    self.confidence = 1.0
                    return
                if vol[k] <= m:
                    d = k - j
                    break
            if d is not None:
                value = 1.0 / (1.0 + d)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'climax_bars_ago': None if j is None else t - j, 'climax_ratio': float(best_r),
                           'bars_to_normal': d}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period + 1
```

```python hand
def hand(df, params):
    w = int(params.get("window", 4))
    bp = int(params.get("base_period", 20))
    mult = float(params.get("multiple", 2.0))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    for i in range(t - w - bp, t + 1):
        if v[i] != v[i]:
            return float("nan")

    def prior_mean(i):
        s = 0.0
        for q in range(i - bp, i):
            s += v[q]
        return s / bp

    # climax bar: largest volume multiple among bars t-w .. t-1, most recent on a tie
    j = None
    best = None
    c = t - 1
    while c >= t - w:
        m = prior_mean(c)
        if not m > 0:
            return float("nan")
        r = v[c] / m
        if best is None or r > best:
            best = r
            j = c
        c -= 1
    if best < mult:
        return 0.0
    for k in range(j + 1, t + 1):
        m = prior_mean(k)
        if not m > 0:
            return float("nan")
        if v[k] <= m:
            return 1.0 / (1.0 + (k - j))
    return 0.0
```

classing: {"information": "volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "1 / (1 + bars from the recent volume climax until a bar's volume is at or under its prior 20-bar mean), 0 while not yet back"}

checks:
ClimaxVolumeNormalisationSpeedComponent: every check passed
the bot's suite: = 1708 passed, 16 skipped, 75 deselected, 95636 warnings in 197.76s (0:03:17) ==
