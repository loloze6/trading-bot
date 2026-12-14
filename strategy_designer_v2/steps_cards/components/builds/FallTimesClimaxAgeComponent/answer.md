# FallTimesClimaxAgeComponent: night20261210_c1_run | 123-02_weakness-far-from-climax-continues_1d | FallTimesClimaxAgeComponent

## attempt 1

answer: built
class: FallTimesClimaxAgeComponent
settings: {"fall_period": 20, "window": 60, "base_period": 90}
reason: No component computes this product. The wished climax age ("ClimaxDayAgeComponent" is not a catalogue class) read from highs, lows and volumes is `BarsSinceLargestVolumeRangeMultipleComponent` (`window`, `base_period`), and the fall is max(0, −`PriceEvolutionOnPeriodComponent` (20)). No config step multiplies two components, so one new class computes F x (1 + age).

table: Regime measures
row: | `FallTimesClimaxAgeComponent` | `fall_period` (20), `window` (60), `base_period` (90) | F x (1 + A). F = max(0, −(close[t] / close[t-`fall_period`] − 1)) x 100. A = t − j, where j is the most recent bar i in t-`window`+1 .. t with the largest s(i) = (volume[i] / mean(volume[i-`base_period`+1 .. i])) x ((high[i] − low[i]) / mean(high[k] − low[k], k = i-`base_period`+1 .. i)). Each base includes bar i. The range factor is 0.0 when its mean is 0 | 0 to below 100 x `window` (0 to below 6000), never negative; no sign of its own. It is 0 when the `fall_period`-bar return is 0 or positive. It grows with the depth of the fall. It equals F on the climax day and grows by F with each day since the climax | regime measure | percent x (1 + bars) | max(`fall_period` + 1, `window` + `base_period` − 1) (149) | close (bars t and t-`fall_period`), volume, high, low (last `window` + `base_period` − 1 rows). A NaN in any value read gives NaN, whatever the sign of the return. A close[t-`fall_period`] not above 0 or a volume base mean not above 0 gives NaN (never on real bars). A range base mean of 0 gives a range factor of 0.0 (never on real bars). These settings raise when the component is built: `fall_period`, `window` or `base_period` not an integer >= 1 | stateless. Equals max(0, −`PriceEvolutionOnPeriodComponent` (`comparison_period` = `fall_period`)) x (1 + `BarsSinceLargestVolumeRangeMultipleComponent` (`window`, `base_period`)). No config step multiplies two components, hence the class. It is continuous in the closes while the same climax bar stays chosen. It jumps when the climax bar changes (a bigger one appears, or it leaves the window). It is 0 whenever the window did not fall. C reads no close, so a buying climax counts too. On 1d bars the defaults give the 20-day fall in percent times (1 + the days since the largest volume-times-range multiple of the last 60 days). No `scaling_factor`: scale it with transforms |

```python class
class FallTimesClimaxAgeComponent(SubStrategyComponent):
    """
    A fall weighted by the age of the window's climax bar, on every bar:

        F = max(0, -(close[t] / close[t - fall_period] - 1)) x 100
        s(i) = (volume[i] / mean(volume[i - base_period + 1 .. i]))
               x ((high[i] - low[i]) / mean(high[k] - low[k], k = i - base_period + 1 .. i))
               (each base includes bar i; the range factor is 0.0 when its mean is 0)
        j = the most recent bar i in t - window + 1 .. t with the largest s(i)
        A = t - j
        raw_value = F x (1 + A)

    Range: 0 to below 100 x window, never negative, no sign of its own. It is 0 when the
    fall_period-bar return is 0 or positive. It equals F on the climax day and grows by F with
    each further day since the climax.
    Warm-up: max(fall_period + 1, window + base_period - 1) rows, bar t included (149 at the defaults).
    NaN: a NaN close at t or t - fall_period, or a NaN volume, high or low in the last
    window + base_period - 1 rows, gives NaN. A close[t - fall_period] not above 0 or a volume
    base mean not above 0 gives NaN (never on real bars).
    Building the component raises for fall_period, window or base_period not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads close[t] and close[t - fall_period], and volume, high and low
    of the last window + base_period - 1 rows, all at or before bar t (the last row of data).
    """

    def __init__(self, name="FallTimesClimaxAge", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_param(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"FallTimesClimaxAgeComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"FallTimesClimaxAgeComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"FallTimesClimaxAgeComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.fall_period = _int_param("fall_period", 20)
        self.window = _int_param("window", 60)
        self.base_period = _int_param("base_period", 90)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        high = data["high"].astype(float).to_numpy()
        low = data["low"].astype(float).to_numpy()
        vol = data["volume"].astype(float).to_numpy()
        n = len(close)
        t = n - 1
        self.confidence = 1.0
        c_now = close[t]
        c_base = close[t - self.fall_period]
        rows = self.window + self.base_period - 1
        start = n - rows
        if (np.isnan(c_now) or np.isnan(c_base)
                or np.isnan(vol[start:]).any() or np.isnan(high[start:]).any()
                or np.isnan(low[start:]).any()):
            self._raw_value = float("nan")
            return
        if not c_base > 0:
            self._raw_value = float("nan")
            return
        best = -np.inf
        j = t
        for i in range(t - self.window + 1, t + 1):
            lo = i - self.base_period + 1
            mv = float(np.mean(vol[lo:i + 1]))
            if not mv > 0:
                self._raw_value = float("nan")
                return
            mr = float(np.mean(high[lo:i + 1] - low[lo:i + 1]))
            rf = (high[i] - low[i]) / mr if mr != 0 else 0.0
            s = vol[i] / mv * rf
            if s >= best:
                best = s
                j = i
        age = t - j
        fall = max(0.0, -(c_now / c_base - 1.0)) * 100.0
        self._raw_value = float(fall * (1.0 + age))
        self.debug_info = {"fall_percent": fall, "climax_age": age, "climax_multiple": float(best)}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.fall_period + 1, self.window + self.base_period - 1)
```

```python hand
def hand(df, params):
    fp = int(params.get("fall_period", 20))
    w = int(params.get("window", 60))
    b = int(params.get("base_period", 90))
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    if c[t] != c[t] or c[t - fp] != c[t - fp]:
        return float("nan")
    first = t - w - b + 2
    for k in range(first, t + 1):
        if v[k] != v[k] or h[k] != h[k] or l[k] != l[k]:
            return float("nan")
    if not c[t - fp] > 0:
        return float("nan")
    best = None
    best_bar = None
    for i in range(t - w + 1, t + 1):
        sv = 0.0
        sr = 0.0
        for k in range(i - b + 1, i + 1):
            sv = sv + v[k]
            sr = sr + (h[k] - l[k])
        mean_v = sv / b
        mean_r = sr / b
        if not mean_v > 0:
            return float("nan")
        range_mult = (h[i] - l[i]) / mean_r if mean_r != 0 else 0.0
        score = (v[i] / mean_v) * range_mult
        if best is None or score >= best:
            best = score
            best_bar = i
    age = t - best_bar
    ret = c[t] / c[t - fp] - 1.0
    fall = -ret * 100.0 if ret < 0 else 0.0
    return fall * (1.0 + age)
```

classing: {"information": "price + volume", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the fall_period-bar fall in percent times (1 + bars since the window's largest volume-times-range multiple bar)"}

checks:
FallTimesClimaxAgeComponent: every check passed
the bot's suite: = 1834 passed, 16 skipped, 75 deselected, 97237 warnings in 407.33s (0:06:47) ==
