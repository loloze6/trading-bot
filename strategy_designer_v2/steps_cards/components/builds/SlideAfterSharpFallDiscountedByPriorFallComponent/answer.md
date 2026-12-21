# SlideAfterSharpFallDiscountedByPriorFallComponent: v8coins_direction_run | 134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins_1d | SlideAfterSharpFallDiscountedByPriorFallComponent

## attempt 1

answer: built
class: SlideAfterSharpFallDiscountedByPriorFallComponent
settings: {"lag": 2, "vol_period": 20, "k": 2.0, "prior_period": 60}
reason: No catalogue component measures the close's slide below a gated sharp-fall day's close in usual moves, discounted by the fall before that day. `LaggedFallToSlideRatioComponent` divides the fall by 1 + the slide, which is a different measure, and `RecoverySpeedAfterSharpFallComponent` measures the regain, not the slide. One new class computes it from closes only.

table: Directional components
row: | `SlideAfterSharpFallDiscountedByPriorFallComponent` | `lag` (2), `vol_period` (20), `k` (2.0), `prior_period` (60) | With e = t − `lag` and r[j] = close[j] / close[j-1] − 1, s = std (ddof 1) of r[e-`vol_period`+1 .. e], bar e's return included. When s > 0 and r[e] / s <= −`k`: max(0, (close[e] − close[t]) / close[e] / s) x 1 / (1 + max(0, −(close[e-1] / close[e-1-`prior_period`] − 1)) x 100). Otherwise 0 | 0 and up, unbounded above, never negative; no sign of its own. It is 0 unless bar e fell `k` usual moves or more, and 0 when close[t] is at or above close[e]. It grows as the close slides further below the fall day's close in usual moves. The weight is above 0 and up to 1: it is 1 when close[e-1] is not below close[e-1-`prior_period`], and it shrinks as that prior fall in percent deepens | graded | usual one-bar moves x weight (0 to 1) | `lag` + max(`vol_period`, `prior_period` + 1) + 1 (64) | Closes only: bars e-`vol_period` .. e, bar e-1-`prior_period` and bar t. A NaN close among them gives NaN, whatever the gate. A close not above 0 among them also gives NaN (never on real bars). s = 0 (a flat return window, never on real bars) gives 0. These settings raise when the component is built: `lag` not an integer >= 1, `vol_period` not an integer >= 2, `k` not a finite number above 0, `prior_period` not an integer >= 1 | stateless. The gate is the sharp-fall test of `RecoverySpeedAfterSharpFallComponent`, except that s includes bar e's own return. The slide is the D of `LaggedFallToSlideRatioComponent` clipped at 0. The prior fall ends at bar e-1, so the fall day cannot deepen it. The value is continuous in close[t] while the gate holds, and it jumps between 0 and its reading where r[e] / s crosses −`k`. On 1d bars the defaults give, two days after a 2-sigma daily fall, the slide since that day in usual 20-day moves, discounted by the 60-day fall into the day before it. `negate` gives the short forecast. No `scaling_factor`: scale it with transforms |

```python class
class SlideAfterSharpFallDiscountedByPriorFallComponent(SubStrategyComponent):
    """
    The slide of the close below the close of a sharp-fall day `lag` bars ago, in usual one-bar moves,
    discounted by the fall that came before that day:

        e = t - lag
        r[j] = close[j] / close[j-1] - 1
        s = std (ddof 1) of r[e-vol_period+1 .. e]            (bar e's own return included)
        gate: s > 0 and r[e] / s <= -k
        slide  = max(0, (close[e] - close[t]) / close[e] / s)
        prior  = max(0, -(close[e-1] / close[e-1-prior_period] - 1)) x 100   (percent)
        raw_value = slide / (1 + prior) inside the gate, 0 outside it

    Range: 0 and up, unbounded above, never negative. It is 0 unless bar e fell k usual moves or more, and 0 when
    close[t] is at or above close[e]. It grows as the close slides further below close[e], and the weight
    1 / (1 + prior) is above 0 and up to 1, shrinking as the prior fall deepens. Use `negate` for a short forecast.
    Warm-up: lag + max(vol_period, prior_period + 1) + 1 rows (64 at the defaults), bar t included.
    NaN: a NaN close among the closes read (bars e-vol_period .. e, bar e-1-prior_period, bar t) gives NaN,
    whatever the gate. A close not above 0 among them also gives NaN (never on real bars). s = 0 gives 0.
    Building the component raises for a lag that is not an integer >= 1, a vol_period that is not an integer >= 2,
    a k that is not a finite number above 0, or a prior_period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of rows up to and including bar t (the last row of
    data): bars e-vol_period .. e, bar e-1-prior_period and bar t, all at or before t.
    """

    def __init__(self, name="SlideAfterSharpFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int(key, default, low):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: {key} must be an integer >= {low}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: {key} must be an integer >= {low}, got {v!r}")
            if iv != v or iv < low:
                raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: {key} must be an integer >= {low}, got {v!r}")
            return iv

        self.lag = _int("lag", 2, 1)
        self.vol_period = _int("vol_period", 20, 2)
        self.prior_period = _int("prior_period", 60, 1)
        k = self.parameters.get("k", 2.0)
        try:
            kf = float(k)
        except (TypeError, ValueError):
            raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: k must be a finite number above 0, got {k!r}")
        if isinstance(k, bool) or not np.isfinite(kf) or not kf > 0:
            raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: k must be a finite number above 0, got {k!r}")
        self.k = kf
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()
        t = len(c) - 1
        e = t - self.lag
        win = c[e - self.vol_period:e + 1]
        base = c[e - 1 - self.prior_period]
        prev = c[e - 1]
        ce = c[e]
        ct = c[t]
        vals = np.concatenate([win, np.array([base, ct])])
        if np.isnan(vals).any() or not (vals > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = win[1:] / win[:-1] - 1.0
        s = float(np.std(r, ddof=1))
        z = float(r[-1] / s) if s > 0 else float("nan")
        if not s > 0 or not z <= -self.k:
            value = 0.0
            slide = 0.0
            prior = 0.0
        else:
            slide = max(0.0, (ce - ct) / ce / s)
            prior = max(0.0, -(prev / base - 1.0)) * 100.0
            value = slide / (1.0 + prior)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'s': s, 'fall_z': z, 'slide': slide, 'prior_fall_pct': prior}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.lag + max(self.vol_period, self.prior_period + 1) + 1
```

```python hand
def hand(df, params):
    import math
    lag = int(params.get("lag", 2))
    n = int(params.get("vol_period", 20))
    k = float(params.get("k", 2.0))
    p = int(params.get("prior_period", 60))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    e = t - lag
    used = [c[j] for j in range(e - n, e + 1)] + [c[e - 1 - p], c[t]]
    for x in used:
        if x != x:
            return float("nan")
        if not x > 0:
            return float("nan")
    rets = []
    for j in range(e - n + 1, e + 1):
        rets.append(c[j] / c[j - 1] - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var += (x - m) ** 2
    s = math.sqrt(var / (len(rets) - 1))
    if not s > 0:
        return 0.0
    if not (rets[-1] / s <= -k):
        return 0.0
    slide = (c[e] - c[t]) / c[e] / s
    if slide < 0:
        slide = 0.0
    fall = -(c[e - 1] / c[e - 1 - p] - 1.0)
    if fall < 0:
        fall = 0.0
    return slide / (1.0 + fall * 100.0)
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the close's slide below a 2-sigma fall day's close lag bars ago, in usual daily moves, discounted by 1 + the 60-day percent fall before that day"}

checks:
SlideAfterSharpFallDiscountedByPriorFallComponent: every check passed
the bot's suite: = 1843 passed, 16 skipped, 76 deselected, 97237 warnings in 464.70s (0:07:44) ==
