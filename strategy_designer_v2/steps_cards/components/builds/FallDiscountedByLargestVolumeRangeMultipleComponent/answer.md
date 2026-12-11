# FallDiscountedByLargestVolumeRangeMultipleComponent: night20261210_c1_run | 123-01_weakness-without-climax-continues_1d | ClimaxModeratedFall

## attempt 1

answer: built
class: FallDiscountedByLargestVolumeRangeMultipleComponent
settings: {"fall_period": 20, "window": 20, "base_period": 90}
reason: No component computes this product. The fall is `FallTimesFallComponent`-style or `PriceEvolutionOnPeriodComponent` negated and clipped, and C is `LargestVolumeTimesRangeRatioInWindowComponent` (`window` 20, `base_period` 90). No config step multiplies two components or gives 1 / (1 + max(0, C − 1)), so one new class computes the combined measure.

table: Directional components
row: | `FallDiscountedByLargestVolumeRangeMultipleComponent` | `fall_period` (20), `window` (20), `base_period` (90) | F / (1 + max(0, C − 1)). F = max(0, −(close[t] / close[t-`fall_period`] − 1)) x 100. C = max over i = t-`window`+1 .. t of (volume[i] / mean(volume[i-`base_period`] .. volume[i-1])) x ((high[i] − low[i]) / mean(high[j] − low[j], j = i-`base_period` .. i-1)). Each bar's two bases exclude that bar. The range factor is 0.0 when its base mean is 0 | 0 to below 100, never negative; no sign of its own. It is 0 when the `fall_period`-bar return is 0 or positive. It grows with the depth of the fall. The weight is above 0 and up to 1: it is 1 while the window's largest volume-times-range multiple is at most 1, and it shrinks as that multiple grows | graded | percent x weight (0 to 1) | max(`fall_period` + 1, `window` + `base_period`) (110) | close (bars t and t-`fall_period`), volume, high, low (last `window` + `base_period` rows). A NaN in any value read gives NaN, whatever the sign of the return. A close[t-`fall_period`] not above 0 gives NaN, and so does a volume base mean not above 0 (never on real bars). A range base mean of 0 gives a range factor of 0.0 (never on real bars). These settings raise when the component is built: `fall_period`, `window` or `base_period` not an integer >= 1 | stateless. Equals max(0, −`PriceEvolutionOnPeriodComponent` (`comparison_period` = `fall_period`)) x 1 / (1 + max(0, `LargestVolumeTimesRangeRatioInWindowComponent` (`window`, `base_period`) − 1)). No config step multiplies two components or gives 1 / (1 + max(0, x − 1)), hence the class. It is continuous in the prices and volumes, and exactly 0 whenever the window did not fall. C reads no close, so it does not tell a selling day from a buying day. On 1d bars the defaults give the 20-day fall in percent, discounted by the largest (volume over its prior 90-day mean) x (range over its prior 90-day mean range) of the last 20 days. One-sided, a quiet-weakness reading; `negate` gives the short forecast. No `scaling_factor`: scale it with transforms |

```python class
class FallDiscountedByLargestVolumeRangeMultipleComponent(SubStrategyComponent):
    """
    A fall discounted by the window's biggest climax bar, on every bar:

        F = max(0, -(close[t] / close[t - fall_period] - 1)) x 100
        for i = t-window+1 .. t:
            vr(i) = volume[i] / mean(volume[i-base_period .. i-1])            (bar i excluded)
            rr(i) = (high[i] - low[i]) / mean(high[j] - low[j], j = i-base_period .. i-1)
                    (0.0 when that mean is 0)
        C = max over i of vr(i) x rr(i)
        raw_value = F / (1 + max(0, C - 1))

    Range: 0 to below 100, never negative, with no sign of its own. The value is 0 when the fall_period-bar
    return is 0 or positive, and it grows with the depth of the fall. The weight is in (0, 1]: it is 1 while
    C <= 1, and it shrinks as the window's largest volume-times-range multiple grows.
    Graded and continuous in the prices and volumes.
    Warm-up: max(fall_period + 1, window + base_period) rows, bar t included.

    NaN: a NaN in any value read (close[t], close[t-fall_period], or the volume, high or low of the last
    window + base_period rows) gives NaN, whatever the sign of the return. A close[t-fall_period] not above 0
    gives NaN, and so does a volume base mean not above 0 (never on real bars). A range base mean of 0 gives a
    range factor of 0.0.
    Building the component raises for fall_period, window or base_period not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads close[t] and close[t-fall_period], and the volume, high and low of bars
    t-window-base_period+1 .. t. All of these are rows up to and including bar t, the last row of data.
    """

    def __init__(self, name="FallDiscountedByClimax", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_param(key, default):
            val = self.parameters.get(key, default)
            if isinstance(val, bool):
                raise ValueError(f"FallDiscountedByLargestVolumeRangeMultipleComponent: {key} must be an integer >= 1, got {val!r}")
            try:
                iv = int(val)
            except (TypeError, ValueError):
                raise ValueError(f"FallDiscountedByLargestVolumeRangeMultipleComponent: {key} must be an integer >= 1, got {val!r}")
            if iv != val or iv < 1:
                raise ValueError(f"FallDiscountedByLargestVolumeRangeMultipleComponent: {key} must be an integer >= 1, got {val!r}")
            return iv

        self.fall_period = _int_param("fall_period", 20)
        self.window = _int_param("window", 20)
        self.base_period = _int_param("base_period", 90)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()
        h = data['high'].astype(float).to_numpy()
        lo = data['low'].astype(float).to_numpy()
        v = data['volume'].astype(float).to_numpy()
        n = len(c)
        t = n - 1
        fp, w, b = self.fall_period, self.window, self.base_period
        start = t - w - b + 1
        c_now = c[t]
        c_base = c[t - fp]
        vv = v[start:t + 1]
        hh = h[start:t + 1]
        ll = lo[start:t + 1]
        if (np.isnan(c_now) or np.isnan(c_base) or np.isnan(vv).any()
                or np.isnan(hh).any() or np.isnan(ll).any()):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if not c_base > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rng = h - lo
        best = None
        best_i = None
        for i in range(t - w + 1, t + 1):
            vb = float(np.mean(v[i - b:i]))
            if not vb > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rb = float(np.mean(rng[i - b:i]))
            rr = 0.0 if rb == 0 else float(rng[i]) / rb
            prod = float(v[i]) / vb * rr
            if best is None or prod >= best:
                best = prod
                best_i = i
        fall = max(0.0, -(float(c_now) / float(c_base) - 1.0)) * 100.0
        weight_c = 1.0 / (1.0 + max(0.0, best - 1.0))
        self._raw_value = float(fall * weight_c)
        self.confidence = 1.0
        self.debug_info = {'fall_pct': fall, 'climax_multiple': best,
                           'climax_bars_ago': t - best_i, 'weight': weight_c}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.fall_period + 1, self.window + self.base_period)
```

```python hand
def hand(df, params):
    fp = int(params.get("fall_period", 20))
    w = int(params.get("window", 20))
    b = int(params.get("base_period", 90))
    close = [float(x) for x in list(df["close"])]
    high = [float(x) for x in list(df["high"])]
    low = [float(x) for x in list(df["low"])]
    vol = [float(x) for x in list(df["volume"])]
    t = len(close) - 1
    # every value read
    vals = [close[t], close[t - fp]]
    for k in range(t - w - b + 1, t + 1):
        vals.append(vol[k])
        vals.append(high[k])
        vals.append(low[k])
    for x in vals:
        if x != x:
            return float("nan")
    if not close[t - fp] > 0:
        return float("nan")
    # largest volume multiple x range multiple in the window, bases excluding the bar
    C = None
    for i in range(t - w + 1, t + 1):
        vs = 0.0
        rs = 0.0
        for j in range(i - b, i):
            vs = vs + vol[j]
            rs = rs + (high[j] - low[j])
        vmean = vs / b
        rmean = rs / b
        if not vmean > 0:
            return float("nan")
        vr = vol[i] / vmean
        if rmean == 0:
            rr = 0.0
        else:
            rr = (high[i] - low[i]) / rmean
        p = vr * rr
        if C is None or p > C:
            C = p
    ret = close[t] / close[t - fp] - 1.0
    fall = -ret * 100.0 if ret < 0 else 0.0
    excess = C - 1.0 if C > 1.0 else 0.0
    return fall / (1.0 + excess)
```

classing: {"information": "price + volume", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the fall_period-bar fall in percent, divided by 1 + the excess over 1 of the window's largest volume-multiple x range-multiple bar"}

checks:
FallDiscountedByLargestVolumeRangeMultipleComponent: every check passed
the bot's suite: = 1832 passed, 16 skipped, 75 deselected, 97237 warnings in 409.41s (0:06:49) ==
