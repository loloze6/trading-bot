# LaggedFallToSlideRatioComponent: v8coins_direction_run | 134-01.g1.b1.g1.d1.d1.b1.d1_sharp-fall-shallow-slide_1d | LaggedFallToSlideRatio

## attempt 1

answer: built
class: LaggedFallToSlideRatioComponent
settings: {"lag": 2, "vol_period": 20}
reason: No component in the catalogue divides a lagged one-bar fall in usual moves by one plus the slide below that bar's close since. Bars are counted in usual moves of the same window. `VolatilityScaledReturnComponent` with `lag` gives only the fall, and no config step divides one component by 1 plus another, so one new class computes the measure.

table: Directional components
row: | `LaggedFallToSlideRatioComponent` | `lag` (2), `vol_period` (20) | F / (1 + D), with e = t − `lag`. s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = e-`vol_period`+1 .. e, bar e's return included. F = max(0, −(close[e] / close[e-1] − 1)) / s. D = max(0, close[e] − close[t]) / close[e] / s. 0.0 when s = 0 | 0 and up, unbounded above, never negative; no sign of its own. It is 0 when bar e did not close down. It equals F when close[t] is at or above close[e]. It grows with bar e's fall in usual moves, and shrinks smoothly as close[t] slides further below close[e] in usual moves | graded | usual one-bar moves / (1 + usual one-bar moves) | `vol_period` + `lag` + 1 (23) | closes only (bars t-`lag`-`vol_period` .. t). A NaN close among them gives NaN, and so does a close not above 0 there (never on real bars). s = 0 (a flat return window, never on real bars) gives 0.0. These settings raise when the component is built: `lag` not an integer >= 0, `vol_period` not an integer >= 2 | stateless. F is max(0, −`VolatilityScaledReturnComponent` (`period` 1, `vol_period`, `lag`)). D is the slide since bar e, counted in the same s. No config step divides one component by 1 + another, hence the class. With `lag` 0, D is 0 and the output is F. It is continuous in the closes and exactly 0 when bar e did not close down. On 1d bars the defaults give the fall of two days ago in usual 20-day moves, discounted by how far the close has slid below that day's close since. One-sided, a sharp-fall-shallow-slide (rebound) reading. No `scaling_factor`: scale it with transforms |

```python class
class LaggedFallToSlideRatioComponent(SubStrategyComponent):
    """
    A lagged sharp fall discounted by the slide since it, on every bar:

        e = t - lag
        r[j] = close[j] / close[j-1] - 1
        s = std (ddof 1) of r[j], j = e-vol_period+1 .. e   (bar e's return included)
        F = max(0, -r[e]) / s
        D = max(0, close[e] - close[t]) / close[e] / s
        raw_value = F / (1 + D)          (0.0 when s = 0)

    Range and sign: 0 and up, unbounded above, never negative, no sign of its own. It is 0 when bar e did not
    close down, and F when close[t] is at or above close[e]. It grows with bar e's fall in usual moves and shrinks
    as close[t] slides further below close[e] in usual moves.
    Warm-up: vol_period + lag + 1 rows (bars t-lag-vol_period .. t).
    NaN: a NaN close among those rows, or a close not above 0 there, gives NaN. s = 0 (a flat return window,
    never on real bars) gives 0.0.
    Building raises for a lag that is not an integer >= 0 or a vol_period that is not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last vol_period + lag + 1 rows of data, that is
    bars t-lag-vol_period .. t, where bar t is the last row; a close is known at its bar's close.
    """

    def __init__(self, name="LaggedFallToSlideRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        lag = self.parameters.get("lag", 2)
        vp = self.parameters.get("vol_period", 20)
        if isinstance(lag, bool) or not isinstance(lag, (int, np.integer, float)) or int(lag) != lag or int(lag) < 0:
            raise ValueError(f"LaggedFallToSlideRatioComponent: lag must be an integer >= 0, got {lag!r}")
        if isinstance(vp, bool) or not isinstance(vp, (int, np.integer, float)) or int(vp) != vp or int(vp) < 2:
            raise ValueError(f"LaggedFallToSlideRatioComponent: vol_period must be an integer >= 2, got {vp!r}")
        self.lag = int(lag)
        self.vol_period = int(vp)
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = need - 1
        e = t - self.lag
        w = c[e - self.vol_period:e + 1]
        r = w[1:] / w[:-1] - 1.0
        s = float(np.std(r, ddof=1))
        if not s > 0:
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {'s': s}
            return
        fall = max(0.0, -float(r[-1])) / s
        slide = max(0.0, float(c[e] - c[t])) / float(c[e]) / s
        self._raw_value = float(fall / (1.0 + slide))
        self.confidence = 1.0
        self.debug_info = {'s': s, 'fall_usual_moves': fall, 'slide_usual_moves': slide, 'lag': self.lag}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.vol_period + self.lag + 1
```

```python hand
def hand(df, params):
    import math
    lag = int(params.get("lag", 2))
    vp = int(params.get("vol_period", 20))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    e = t - lag
    used = c[e - vp:t + 1]
    for x in used:
        if x != x or not x > 0:
            return float("nan")
    rets = []
    for j in range(e - vp + 1, e + 1):
        rets.append(c[j] / c[j - 1] - 1.0)
    mean = sum(rets) / len(rets)
    var = 0.0
    for x in rets:
        var = var + (x - mean) ** 2
    var = var / (len(rets) - 1)
    s = math.sqrt(var)
    if not s > 0:
        return 0.0
    r_e = c[e] / c[e - 1] - 1.0
    fall = -r_e / s if r_e < 0 else 0.0
    drop = c[e] - c[t]
    slide = drop / c[e] / s if drop > 0 else 0.0
    return fall / (1.0 + slide)
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the fall of bar t-lag in usual moves divided by 1 plus the slide of the close below that bar's close since, in the same usual moves; it grows with the more recent move's rise back toward that close"}

checks:
LaggedFallToSlideRatioComponent: every check passed
the bot's suite: = 1842 passed, 16 skipped, 76 deselected, 97237 warnings in 460.58s (0:07:40) ==
