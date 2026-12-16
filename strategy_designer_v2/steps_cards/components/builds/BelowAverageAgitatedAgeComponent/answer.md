# BelowAverageAgitatedAgeComponent: v8_risingcalmlong_run | 133-01.e2.e1.e1_young-calm-uptrend-continues_1d | RisingCalmYouthComponent

## attempt 1

answer: built
class: BelowAverageAgitatedAgeComponent
settings: {"period": 200, "vol_period": 90, "lookback_period": 365, "max_bars": 365, "offset": 20, "trend_side": "above", "swing_side": "at_or_under", "form": "youth", "min_age": 14}
reason: `BelowAverageAgitatedAgeComponent` already measures the joint age of a side of the SMA and a side of the swing's median, but only for the below-and-agitated sides and only as a raw age. The wish needs the above-and-calm sides and a youth weight, which no config step gives (`negate` does not swap the sides, and nothing gives 1 / (1 + x) or a gate), so the class is rewritten with `trend_side`, `swing_side`, `form` and `min_age`; the defaults keep today's output.

table: Regime measures
row: | `BelowAverageAgitatedAgeComponent` | `period` (200), `vol_period` (90), `lookback_period` (365), `max_bars` (365), `offset` (0), `trend_side` ("below"), `swing_side` ("above"), `form` ("age"), `min_age` (14) | n_trend = the number of consecutive bars i ending at t (bar t included) with close[i] < mean(close[i-`period`+1 .. i]) (`trend_side` "below") or close[i] > that mean ("above"), capped at `max_bars`. r[j] = (close[j] − close[j-1]) / close[j]; s[i] = std (ddof 1) of r over the `vol_period` bars ending at i; up[i] = (share of s[i-`lookback_period`] .. s[i] at or under s[i]) > 0.5, as in `VolatilityMedianAgeComponent`. n_swing = the number of consecutive bars i ending at t with up[i] (`swing_side` "above") or not up[i] ("at_or_under"), capped at `max_bars`. In the stretch (both conditions hold on bar t), age = min(n_trend, n_swing) − `offset`. `form` "age": age. `form` "youth": 0 when age < `min_age`, else 1 / (1 + (age − `min_age`) / `min_age`). Outside the stretch: 0. At the wished settings: 1 / (1 + max(0, a − 14) / 14) for a = min(n_above, n_calm) − 20 >= 14, else 0 | "age": 0 outside the stretch; inside it 1 − `offset` .. `max_bars` − `offset`, integers. "youth": 0 to 1, never negative, no direction; 0 outside the stretch and while age < `min_age`, 1 at age = `min_age`, then shrinking smoothly (14/15, 14/16, ...) as the stretch ages, down to 1 / (1 + (`max_bars` − `offset` − `min_age`) / `min_age`) at the cap | regime measure | "age": bars. "youth": dimensionless (0 to 1) | max(`period` + `max_bars` − 1, `vol_period` + `lookback_period` + `max_bars`) (820) | closes only (last (warmup) rows). A NaN close among them gives NaN, and so does a close not above 0 there (never on real bars). These settings raise when the component is built: `period` < 2, `vol_period` < 2, `lookback_period` < 1, `max_bars` < 1, `offset` not a finite number, `trend_side` other than "below" or "above", `swing_side` other than "above" or "at_or_under", `form` other than "age" or "youth", `min_age` not a finite number above 0 | stateless. `trend_side` "below", `swing_side` "above" and `form` "age" (the defaults) are the original output, unchanged. A tie close = SMA is on neither side. "above" with "at_or_under" is the rising-calm stretch, the joint age of `MovingAverageAgeComponent` (above side) and `VolatilityMedianAgeComponent` (negative side). `negate` does not swap the sides, and no config step gives the youth weight, hence the settings. "youth" jumps from 0 to 1 at age = `min_age` and back to 0 at exit, and declines smoothly in between. `min_age` is read only by "youth". On 1d bars the wished settings give 1 two weeks after the calm uptrend has held 20 days, fading as it ages. No `scaling_factor`: scale it with transforms |

```python class
class BelowAverageAgitatedAgeComponent(SubStrategyComponent):
    """
    Joint age of a side of the SMA and a side of the swing's median, on every bar.

        n_trend = the number of consecutive bars i ending at t (bar t included) with
                  close[i] < mean(close[i-period+1 .. i])   (trend_side "below", default)
                  close[i] > mean(close[i-period+1 .. i])   (trend_side "above")
                  capped at max_bars. A tie close = SMA is on neither side.
        r[j] = (close[j] - close[j-1]) / close[j]
        s[i] = std (ddof 1) of r[i-vol_period+1 .. i]
        up[i] = (share of s[i-lookback_period] .. s[i] at or under s[i]) > 0.5
        n_swing = the number of consecutive bars i ending at t with
                  up[i]       (swing_side "above", default)
                  not up[i]   (swing_side "at_or_under": the swing at or under its median)
                  capped at max_bars.
        In the stretch (n_trend >= 1 and n_swing >= 1), age = min(n_trend, n_swing) - offset:
            form "age" (default): raw_value = age
            form "youth":         raw_value = 0 if age < min_age
                                  else 1 / (1 + (age - min_age) / min_age)
        Outside the stretch: raw_value = 0.

    The defaults (trend_side "below", swing_side "above", form "age") are the original output, unchanged.
    Range: "age": 0 outside; 1 - offset .. max_bars - offset inside (integers). "youth": 0 to 1, never
    negative: 1 at age = min_age, shrinking smoothly as the stretch ages, 0 before min_age and outside.
    Warm-up: max(period + max_bars - 1, vol_period + lookback_period + max_bars) rows, bar t included.
    NaN: a NaN close among those rows gives NaN, and so does a close not above 0 there.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last (warm-up) rows of data, ending at
    bar t, the last row; every SMA, return, swing and rank at bar i uses closes up to bar i <= t.
    """

    def __init__(self, name="Below average agitated age", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters
        self.period = int(p.get("period", 200))
        if self.period < 2:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: period must be >= 2, got {self.period}")
        self.vol_period = int(p.get("vol_period", 90))
        if self.vol_period < 2:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: vol_period must be >= 2, got {self.vol_period}")
        self.lookback_period = int(p.get("lookback_period", 365))
        if self.lookback_period < 1:
            raise ValueError(
                f"BelowAverageAgitatedAgeComponent: lookback_period must be >= 1, got {self.lookback_period}")
        self.max_bars = int(p.get("max_bars", 365))
        if self.max_bars < 1:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: max_bars must be >= 1, got {self.max_bars}")
        off = p.get("offset", 0)
        try:
            off_f = float(off)
        except (TypeError, ValueError):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: offset must be a finite number, got {off!r}")
        if isinstance(off, bool) or not np.isfinite(off_f):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: offset must be a finite number, got {off!r}")
        self.offset = off_f
        self.trend_side = p.get("trend_side", "below")
        if self.trend_side not in ("below", "above"):
            raise ValueError(
                f"BelowAverageAgitatedAgeComponent: trend_side must be 'below' or 'above', got {self.trend_side!r}")
        self.swing_side = p.get("swing_side", "above")
        if self.swing_side not in ("above", "at_or_under"):
            raise ValueError(
                "BelowAverageAgitatedAgeComponent: swing_side must be 'above' or 'at_or_under', "
                f"got {self.swing_side!r}")
        self.form = p.get("form", "age")
        if self.form not in ("age", "youth"):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: form must be 'age' or 'youth', got {self.form!r}")
        ma = p.get("min_age", 14)
        try:
            ma_f = float(ma)
        except (TypeError, ValueError):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: min_age must be a finite number > 0, got {ma!r}")
        if isinstance(ma, bool) or not np.isfinite(ma_f) or not ma_f > 0:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: min_age must be a finite number > 0, got {ma!r}")
        self.min_age = ma_f
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        W = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-W:]
        self.confidence = 1.0
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            return
        t = W - 1
        P, vp, L, mb = self.period, self.vol_period, self.lookback_period, self.max_bars

        n_trend = 0
        for k in range(mb):
            i = t - k
            sma = float(np.mean(c[i - P + 1:i + 1]))
            ok = (c[i] > sma) if self.trend_side == "above" else (c[i] < sma)
            if ok:
                n_trend += 1
            else:
                break

        r = np.full(W, np.nan)
        r[1:] = (c[1:] - c[:-1]) / c[1:]
        s = np.full(W, np.nan)
        first = t - mb + 1 - L
        for i in range(first, W):
            s[i] = float(np.std(r[i - vp + 1:i + 1], ddof=1))
        n_swing = 0
        for k in range(mb):
            i = t - k
            win = s[i - L:i + 1]
            up = (np.count_nonzero(win <= s[i]) / (L + 1)) > 0.5
            ok = up if self.swing_side == "above" else (not up)
            if ok:
                n_swing += 1
            else:
                break

        if n_trend >= 1 and n_swing >= 1:
            age = float(min(n_trend, n_swing)) - self.offset
            if self.form == "age":
                value = age
            elif age < self.min_age:
                value = 0.0
            else:
                value = 1.0 / (1.0 + (age - self.min_age) / self.min_age)
        else:
            age = None
            value = 0.0
        self._raw_value = float(value)
        self.debug_info = {"n_trend": n_trend, "n_swing": n_swing, "age": age,
                           "trend_side": self.trend_side, "swing_side": self.swing_side, "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period + self.max_bars - 1, self.vol_period + self.lookback_period + self.max_bars)
```

```python hand
def hand(df, params):
    import math
    P = int(params.get("period", 200))
    vp = int(params.get("vol_period", 90))
    L = int(params.get("lookback_period", 365))
    mb = int(params.get("max_bars", 365))
    offset = float(params.get("offset", 0))
    tside = params.get("trend_side", "below")
    sside = params.get("swing_side", "above")
    form = params.get("form", "age")
    min_age = float(params.get("min_age", 14))
    close = [float(x) for x in list(df["close"])]
    need = max(P + mb - 1, vp + L + mb)
    rows = close[len(close) - need:]
    for x in rows:
        if x != x or not x > 0:
            return float("nan")
    t = len(close) - 1

    def sma_at(i):
        total = 0.0
        for j in range(i - P + 1, i + 1):
            total += close[j]
        return total / P

    def ret(j):
        return (close[j] - close[j - 1]) / close[j]

    def swing(i):
        xs = [ret(j) for j in range(i - vp + 1, i + 1)]
        m = sum(xs) / len(xs)
        ss = 0.0
        for x in xs:
            ss += (x - m) * (x - m)
        return math.sqrt(ss / (len(xs) - 1))

    def above_median(i):
        si = swing(i)
        cnt = 0
        for k in range(i - L, i + 1):
            if swing(k) <= si:
                cnt += 1
        return cnt / (L + 1) > 0.5

    n_trend = 0
    i = t
    while n_trend < mb:
        m = sma_at(i)
        side_ok = close[i] > m if tside == "above" else close[i] < m
        if not side_ok:
            break
        n_trend += 1
        i -= 1

    n_swing = 0
    i = t
    while n_swing < mb:
        up = above_median(i)
        side_ok = up if sside == "above" else (not up)
        if not side_ok:
            break
        n_swing += 1
        i -= 1

    if n_trend == 0 or n_swing == 0:
        return 0.0
    age = min(n_trend, n_swing) - offset
    if form == "age":
        return float(age)
    if age < min_age:
        return 0.0
    return 1.0 / (1.0 + max(0.0, age - min_age) / min_age)
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "several rules combined", "why": "the youth of a stretch where the close holds above its 200-day SMA while the 90-day swing stays at or under its past-year median, 1 two weeks after the 20-day hold and fading as it ages"}

checks:
BelowAverageAgitatedAgeComponent: every check passed
the bot's suite: = 1841 passed, 16 skipped, 76 deselected, 97237 warnings in 562.70s (0:09:22) ==
