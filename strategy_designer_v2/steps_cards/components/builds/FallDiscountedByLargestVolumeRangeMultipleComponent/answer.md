# FallDiscountedByLargestVolumeRangeMultipleComponent: night20261210_c1_run | 123-03_drawdown-without-climax-extends_1d | DepthBelowHighPerClimaxSize

## attempt 1

answer: built
class: FallDiscountedByLargestVolumeRangeMultipleComponent
settings: {"fall_period": 60, "window": 20, "base_period": 90, "reference": "high"}
reason: `FallDiscountedByLargestVolumeRangeMultipleComponent` already divides a fall in percent by 1 + max(0, C − 1), where C is the window's largest volume-times-range multiple. Its fall, however, is measured from close[t-`fall_period`], and the wish measures it from the highest close of the period. This is the same quantity against another reference (rule 1), so the class gains a `reference` setting: "close_ago" by default, which leaves today's output unchanged, and "high", which is the depth below the `fall_period`-bar closing high.

table: Directional components
row: | `FallDiscountedByLargestVolumeRangeMultipleComponent` | `fall_period` (20), `window` (20), `base_period` (90), `reference` ("close_ago") | F / (1 + max(0, C − 1)). `reference` "close_ago": F = max(0, −(close[t] / close[t-`fall_period`] − 1)) x 100. `reference` "high": F = (H − close[t]) / H x 100, H = max(close[t-`fall_period`+1 .. t]), bar t included. C = max over i = t-`window`+1 .. t of (volume[i] / mean(volume[i-`base_period`] .. volume[i-1])) x ((high[i] − low[i]) / mean(high[j] − low[j], j = i-`base_period` .. i-1)). Each bar's two bases exclude that bar. The range factor is 0.0 when its base mean is 0. With `fall_period` 60, `window` 20, "high": (max(close[t-59..t]) − close[t]) / max(close[t-59..t]) x 100 / (1 + max(0, C − 1)) | 0 to below 100, never negative; no sign of its own. "close_ago" is 0 when the `fall_period`-bar return is 0 or positive. "high" is 0 at a new `fall_period`-bar closing high. Both grow with the depth of the fall. The weight is above 0 and up to 1: it is 1 while C is at most 1, and it shrinks as C grows | graded | percent x weight (0 to 1) | max(`fall_period` + 1, `window` + `base_period`) with "close_ago" (110); max(`fall_period`, `window` + `base_period`) with "high" (110 at the wished settings) | "close_ago": close at bars t and t-`fall_period`. "high": close over the last `fall_period` rows. Both also read volume, high and low over the last `window` + `base_period` rows. A NaN in any value read gives NaN, whatever the sign of the move. A close[t-`fall_period`] not above 0 ("close_ago") or an H not above 0 ("high") gives NaN, and so does a volume base mean not above 0 (never on real bars). A range base mean of 0 gives a range factor of 0.0 (never on real bars). These settings raise when the component is built: `fall_period`, `window` or `base_period` not an integer >= 1, `reference` other than "close_ago" or "high" | stateless. `reference` "close_ago" (default) is the original output, unchanged. With "high", F is −`DistanceFromHighComponent` (`period` = `fall_period`, `source` "close", `exclude_current` 0, `form` "percent"). No config step multiplies two components or gives 1 / (1 + max(0, x − 1)), hence the class. It is continuous in the prices and volumes. C reads no close, so it does not tell a selling day from a buying day. On 1d bars the wished settings give the depth under the 60-day closing high in percent, discounted by the largest (volume over its prior 90-day mean) x (range over its prior 90-day mean range) of the last 20 days. One-sided, a quiet-weakness reading; `negate` gives the short forecast. No `scaling_factor`: scale it with transforms |

```python class
class FallDiscountedByLargestVolumeRangeMultipleComponent(SubStrategyComponent):
    """
    A fall in percent, discounted by the window's largest volume-times-range multiple:

        reference = "close_ago" (default): F = max(0, -(close[t] / close[t-fall_period] - 1)) x 100
        reference = "high":                F = (H - close[t]) / H x 100,
                                           H = max(close[t-fall_period+1 .. t]), bar t included
        C = max over i = t-window+1 .. t of
              (volume[i] / mean(volume[i-base_period .. i-1]))
            x ((high[i] - low[i]) / mean(high[j] - low[j], j = i-base_period .. i-1))
            (each base excludes its own bar; the range factor is 0.0 when its base mean is 0)
        raw_value = F / (1 + max(0, C - 1))

    Range: 0 to below 100, never negative, no sign of its own. It is 0 when the fall_period-bar return is
    0 or positive ("close_ago") or at a new fall_period-bar closing high ("high"). The weight is above 0 and
    up to 1: it is 1 while C <= 1 and shrinks as C grows.
    Warm-up: max(fall_period + 1, window + base_period) with "close_ago"; max(fall_period, window + base_period)
    with "high".
    NaN: a NaN in any value read gives NaN, whatever the sign of the move. A close[t-fall_period] not above 0
    ("close_ago"), an H not above 0 ("high") or a volume base mean not above 0 also gives NaN (never on real
    bars). A range base mean of 0 gives a range factor of 0.0.
    reference "close_ago" is the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads close, volume, high and low only from the rows up to and including bar t (the
    last row of data): closes at t and t-fall_period, or the last fall_period closes, and volume, high and low
    over the last window + base_period rows.
    """

    def __init__(self, name="FallDiscountedByLargestVolumeRangeMultiple", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_ge1(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"FallDiscountedByLargestVolumeRangeMultipleComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"FallDiscountedByLargestVolumeRangeMultipleComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"FallDiscountedByLargestVolumeRangeMultipleComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.fall_period = _int_ge1("fall_period", 20)
        self.window = _int_ge1("window", 20)
        self.base_period = _int_ge1("base_period", 90)
        self.reference = self.parameters.get("reference", "close_ago")
        if self.reference not in ("close_ago", "high"):
            raise ValueError(
                f"FallDiscountedByLargestVolumeRangeMultipleComponent: reference must be 'close_ago' or 'high', got {self.reference!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        n = len(close)
        t = n - 1
        invalid = False

        fp = self.fall_period
        if self.reference == "high":
            win = close[n - fp:]
            ct = close[t]
            if np.isnan(win).any():
                invalid = True
                F = float("nan")
            else:
                H = float(win.max())
                if not H > 0:
                    invalid = True
                    F = float("nan")
                else:
                    F = max(0.0, (H - ct) / H * 100.0)
        else:
            c0 = close[t - fp]
            ct = close[t]
            if np.isnan(c0) or np.isnan(ct) or not c0 > 0:
                invalid = True
                F = float("nan")
            else:
                F = max(0.0, -(ct / c0 - 1.0)) * 100.0

        rng = high - low
        b = self.base_period
        C = -np.inf
        for k in range(self.window):
            i = t - self.window + 1 + k
            vb = vol[i - b:i]
            rb = rng[i - b:i]
            if np.isnan(vb).any() or np.isnan(rb).any() or np.isnan(vol[i]) or np.isnan(rng[i]):
                invalid = True
                continue
            vm = float(vb.mean())
            if not vm > 0:
                invalid = True
                continue
            rm = float(rb.mean())
            rr = float(rng[i]) / rm if rm != 0 else 0.0
            prod = float(vol[i]) / vm * rr
            if prod > C:
                C = prod

        if invalid:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(F / (1.0 + max(0.0, C - 1.0)))
        self.confidence = 1.0
        self.debug_info = {'fall': F, 'climax_multiple': C, 'reference': self.reference}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.reference == "high":
            return max(self.fall_period, self.window + self.base_period)
        return max(self.fall_period + 1, self.window + self.base_period)
```

```python hand
def hand(df, params):
    fp = int(params.get("fall_period", 20))
    w = int(params.get("window", 20))
    b = int(params.get("base_period", 90))
    ref = params.get("reference", "close_ago")
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(c) - 1
    nan = float("nan")

    def isnan(x):
        return x != x

    # the fall
    if ref == "high":
        vals = [c[t - k] for k in range(fp)]
        for x in vals:
            if isnan(x):
                return nan
        H = vals[0]
        for x in vals:
            if x > H:
                H = x
        if not H > 0:
            return nan
        F = (H - c[t]) / H * 100.0
        if F < 0:
            F = 0.0
    else:
        c0 = c[t - fp]
        if isnan(c0) or isnan(c[t]) or not c0 > 0:
            return nan
        ret = c[t] / c0 - 1.0
        F = -ret * 100.0 if ret < 0 else 0.0

    # the largest volume-times-range multiple of the window
    best = None
    for i in range(t - w + 1, t + 1):
        if isnan(v[i]) or isnan(h[i]) or isnan(l[i]):
            return nan
        vs = 0.0
        rs = 0.0
        for j in range(i - b, i):
            if isnan(v[j]) or isnan(h[j]) or isnan(l[j]):
                return nan
            vs += v[j]
            rs += h[j] - l[j]
        vm = vs / b
        rm = rs / b
        if not vm > 0:
            return nan
        rr = (h[i] - l[i]) / rm if rm != 0 else 0.0
        m = v[i] / vm * rr
        if best is None or m > best:
            best = m
    excess = best - 1.0
    if excess < 0:
        excess = 0.0
    return F / (1.0 + excess)
```

classing: {"information": "price + volume", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "depth of the close under its 60-day closing high in percent, divided by 1 + the excess over 1 of the 20-day largest volume-times-range multiple (reference=close_ago: reading move)"}

checks:
FallDiscountedByLargestVolumeRangeMultipleComponent: every check passed
the bot's suite: = 1834 passed, 16 skipped, 75 deselected, 97237 warnings in 401.73s (0:06:41) ==
