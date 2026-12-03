# BelowAverageAgitatedAgeComponent: loop20261203b_r04_run | 103-01_aged-falling-agitated-stretch-rise_1d | FallingAgitatedStretchAgeComponent

## attempt 1

answer: built
class: BelowAverageAgitatedAgeComponent
settings: {"period": 200, "vol_period": 90, "lookback_period": 365, "max_bars": 365, "offset": 19}
reason: The catalogue has each state's age on its own (`MovingAverageAgeComponent` for closes under the SMA, `VolatilityMedianAgeComponent` for the swing above its median). No component and no config step gives the age of the joint state, min(n_trend, n_agit), so one new class computes it. The wished −19 is a setting, `offset`, because no config step adds a constant; its default of 0 gives the plain joint age.
table: Regime measures
row: | `BelowAverageAgitatedAgeComponent` | `period` (200), `vol_period` (90), `lookback_period` (365), `max_bars` (365), `offset` (0) | min(n_trend, n_agit) − `offset` when close[t] < SMA(`period`)[t] and the swing is up on bar t, else 0. n_trend = the number of consecutive bars i ending at t (bar t included) with close[i] < mean(close[i-`period`+1 .. i]), capped at `max_bars`. n_agit = the number of consecutive bars i ending at t with up[i], capped at `max_bars`. r[j] = (close[j] − close[j-1]) / close[j]; s[i] = std (ddof 1) of r over the `vol_period` bars ending at i; up[i] = (share of s[i-`lookback_period`] .. s[i] at or under s[i]) > 0.5, as in `VolatilityMedianAgeComponent`. With `offset` 19: min(n_trend, n_agit) − 19 inside the stretch | 0 outside the stretch; inside it 1 − `offset` .. `max_bars` − `offset`, integers (1 to 365 at the defaults; −18 to 346 at the wished settings, where 0 also reads a 19-bar stretch). Size grows by one with each further bar in the stretch; no sign of its own | regime measure | bars | max(`period` + `max_bars` − 1, `vol_period` + `lookback_period` + `max_bars`) (820) | closes only (last (warmup) rows). A NaN close among them gives NaN; a close not above 0 there gives NaN (never on real bars). These settings raise when the component is built: `period` < 2, `vol_period` < 2, `lookback_period` < 1, `max_bars` < 1, `offset` not a finite number | stateless. It is the joint age of `MovingAverageAgeComponent` (below side, `fast_period` none) and `VolatilityMedianAgeComponent` (up side). Like them, it jumps at entry into the stretch and at exit to 0, so it belongs in regime rules. A tie close = SMA counts as not below. The cap does not bind on real 1d stretches at 365. No config step adds a constant, hence `offset`. No `scaling_factor`: scale it with transforms |

```python class
class BelowAverageAgitatedAgeComponent(SubStrategyComponent):
    """
    How long the coin has been both below its moving average and agitated:

        trend(i) = close[i] < mean(close[i-period+1 .. i])                          (bar i included)
        r[j]     = (close[j] - close[j-1]) / close[j]
        s[i]     = std (ddof 1) of r[i-vol_period+1 .. i]
        agit(i)  = (number of k in i-lookback_period .. i with s[k] <= s[i]) / (lookback_period + 1) > 0.5
        n_trend  = consecutive bars i ending at t (bar t included) with trend(i), capped at max_bars
        n_agit   = consecutive bars i ending at t with agit(i), capped at max_bars
        raw_value = min(n_trend, n_agit) - offset   when n_trend > 0 and n_agit > 0
                  = 0                               otherwise

    The swing and its median test are those of VolatilityMedianAgeComponent.
    Range: 0 outside the stretch. Inside it, integers from 1 - offset to max_bars - offset. The size grows by one
    with each further bar in the stretch. It jumps at entry and at exit, so it is a regime measure.
    Warm-up: max(period + max_bars - 1, vol_period + lookback_period + max_bars) rows, bar t included.
    NaN: a NaN close among those rows, or a close not above 0 there (never on real bars), gives NaN.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last (warm-up) rows of data, ending at bar t,
    the last row. Every state of bar i uses closes up to bar i <= t.
    """

    def __init__(self, name="BelowAverageAgitatedAge", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 200))
        self.vol_period = int(self.parameters.get("vol_period", 90))
        self.lookback_period = int(self.parameters.get("lookback_period", 365))
        self.max_bars = int(self.parameters.get("max_bars", 365))
        off = self.parameters.get("offset", 0)
        try:
            off = float(off)
        except (TypeError, ValueError):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: offset must be a number, got {off!r}")
        if not np.isfinite(off):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: offset must be finite, got {off!r}")
        self.offset = off
        if self.period < 2:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: period must be >= 2, got {self.period}")
        if self.vol_period < 2:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.lookback_period < 1:
            raise ValueError(
                f"BelowAverageAgitatedAgeComponent: lookback_period must be >= 1, got {self.lookback_period}")
        if self.max_bars < 1:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: max_bars must be >= 1, got {self.max_bars}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        m = self.get_required_periods()
        close = data["close"].astype(float).to_numpy()[-m:]
        if np.isnan(close).any() or not (close > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = m - 1
        r = np.full(m, np.nan)
        r[1:] = (close[1:] - close[:-1]) / close[1:]
        first_s = t - self.max_bars + 1 - self.lookback_period
        s = np.full(m, np.nan)
        for i in range(first_s, m):
            s[i] = float(np.std(r[i - self.vol_period + 1:i + 1], ddof=1))

        n_trend = 0
        for k in range(self.max_bars):
            i = t - k
            sma = float(np.mean(close[i - self.period + 1:i + 1]))
            if close[i] < sma:
                n_trend += 1
            else:
                break
        n_agit = 0
        for k in range(self.max_bars):
            i = t - k
            w = s[i - self.lookback_period:i + 1]
            share = float(np.sum(w <= s[i])) / len(w)
            if share > 0.5:
                n_agit += 1
            else:
                break
        if n_trend > 0 and n_agit > 0:
            self._raw_value = float(min(n_trend, n_agit) - self.offset)
        else:
            self._raw_value = 0.0
        self.confidence = 1.0
        self.debug_info = {"n_trend": n_trend, "n_agit": n_agit, "offset": self.offset}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period + self.max_bars - 1, self.vol_period + self.lookback_period + self.max_bars)
```

```python hand
def hand(df, params):
    import math
    period = int(params.get("period", 200))
    vp = int(params.get("vol_period", 90))
    lb = int(params.get("lookback_period", 365))
    cap = int(params.get("max_bars", 365))
    offset = float(params.get("offset", 0))
    c = [float(x) for x in list(df["close"])]
    need = max(period + cap - 1, vp + lb + cap)
    c = c[-need:]
    for x in c:
        if x != x or not x > 0:
            return float("nan")
    t = len(c) - 1

    def ret(j):
        return (c[j] - c[j - 1]) / c[j]

    def swing(i):
        xs = [ret(j) for j in range(i - vp + 1, i + 1)]
        mu = sum(xs) / len(xs)
        ss = 0.0
        for x in xs:
            ss += (x - mu) * (x - mu)
        return math.sqrt(ss / (len(xs) - 1))

    def below(i):
        tot = 0.0
        for j in range(i - period + 1, i + 1):
            tot += c[j]
        return c[i] < tot / period

    def agitated(i):
        si = swing(i)
        count = 0
        for k in range(i - lb, i + 1):
            if swing(k) <= si:
                count += 1
        return count / (lb + 1) > 0.5

    n_trend = 0
    i = t
    while n_trend < cap and below(i):
        n_trend += 1
        i -= 1
    n_agit = 0
    i = t
    while n_agit < cap and agitated(i):
        n_agit += 1
        i -= 1
    if n_trend > 0 and n_agit > 0:
        return float(min(n_trend, n_agit) - offset)
    return 0.0
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the number of bars the close has stayed below its SMA while the return swing stayed above its past median, minus an offset"}

checks:
BelowAverageAgitatedAgeComponent: every check passed
the bot's suite: = 1700 passed, 16 skipped, 75 deselected, 95636 warnings in 185.23s (0:03:05) ==
