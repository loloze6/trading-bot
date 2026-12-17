# QuietHoursScaledReversalComponent: n1217_hour_run | 133-03_thinner-hours-larger-reversal_1h | HabitualQuietHoursReversal

## attempt 1

answer: built
class: QuietHoursScaledReversalComponent
settings: {"period": 4, "window": 720, "days": 30, "step": 24}
reason: No component computes this measure. It is the negated `MeanAbsScaledReturnComponent` (`period` 4, `window` 720) times a habitual profile of the move's own `period` clock hours: the days' mean volume over those hours' mean volume. `HourVolumeProfileComponent` reads only one slot and gives the inverse ratio, and no config step multiplies two components, so a new class is needed.

table: Directional components
row: | `QuietHoursScaledReversalComponent` | `period` (4), `window` (720), `days` (30), `step` (24) | −(close[t] / close[t-`period`] − 1) / m x Vb / Vs. m = mean over i = t-`window`+1 .. t of abs(close[i] / close[i-`period`] − 1), the overlapping `period`-bar returns ending at each of the last `window` bars, bar t included. Vs = mean of volume over the slot bars t-`step`·k-`period`+1 .. t-`step`·k, k = 1 .. `days`: the same `period` clock hours as the move, on each of the `days` prior days. Vb = mean(volume[t-`step`·`days`-`period`+1 .. t-`period`]), the `days` x `step` bars of those days, each day starting on its first slot bar. The output is 0 when m = 0. On 1h bars at the wished settings: −(close[t]/close[t-4] − 1) / m720 x (mean volume of bars t-723 .. t-4) / (mean volume of bars t-24k-3 .. t-24k, k = 1..30) | unbounded, signed against the move: positive after a fall, negative after a rise, 0 for a flat move. The move factor is at most `window` in size. The volume factor is at least `period`/`step` (1/6 at the defaults) and unbounded above; it is 1 when those hours habitually trade the days' average volume and grows as they are habitually quieter | graded | usual `period`-bar moves x ratio of mean volumes (days over slot hours) | max(`window` + `period`, `step` x `days` + `period`) (724) | close (last `window` + `period` rows) and volume (bars t-`step`·`days`-`period`+1 .. t-`period`). A NaN among them gives NaN, and so does a close not above 0 there (never on real bars). A base or slot mean volume not above 0 gives NaN (never on real bars). m = 0 gives 0 (never on real bars; the move is then 0 too). These settings raise when the component is built: `period` not an integer >= 1, `window` not an integer >= 1, `days` not an integer >= 1, `step` not an integer >= 2, `period` > `step` | stateless. Hours are counted in bars, not read from the timestamp, as in `HourVolumeProfileComponent`: on 1h bars with no missing bars, `step` 24 gives the UTC hours. The slot hours are those of the move's own bars t-`period`+1 .. t, read on the prior days only, so the profile is habitual: bars t-`period`+1 .. t, today's, are not read for volume. The slot bars lie inside the base. It is continuous in the closes and volumes. It equals −`MeanAbsScaledReturnComponent` (`period`, `window`) x the inverse of a `period`-slot `HourVolumeProfileComponent`. No config step multiplies two components, hence the class. `negate` gives the with-the-move reading. No `scaling_factor`: scale it with transforms |

```python class
class QuietHoursScaledReversalComponent(SubStrategyComponent):
    """
    A move faded in usual moves, weighted by how habitually quiet its clock hours are:

        P = period, W = window, D = days, S = step, t = the last row
        R    = close[t] / close[t-P] - 1
        m    = mean over i = t-W+1 .. t of abs(close[i] / close[i-P] - 1)   (bar t included)
        slot = volume[t-S*k-P+1 .. t-S*k], k = 1 .. D   (the move's P clock hours on each of the D prior days)
        base = volume[t-S*D-P+1 .. t-P]   (the D x S bars of those days, each starting on its first slot bar)
        raw_value = -(R / m) * mean(base) / mean(slot)      (0.0 when m = 0)

    Range and sign: unbounded and signed against the move. It is positive after a fall, negative after a rise, and
    0 for a flat move. The move factor is at most W in size. The volume factor is at least P / S, is 1 when the
    hours trade the days' average, and grows as they are habitually quieter.
    Warm-up: max(W + P, S*D + P) rows, bar t included.
    NaN: a NaN close or volume among the rows read gives NaN, and so does a close not above 0 among the closes read.
    A base or slot mean volume not above 0 also gives NaN. m = 0 gives 0.0.
    Building raises for period, window or days that is not an integer >= 1, step that is not an integer >= 2, or
    period > step.

    WHY THIS CANNOT LEAK: it reads the closes of rows t-W-P+1 .. t and the volumes of rows t-S*D-P+1 .. t-P, all
    at or before the last row of data (bar t); a bar's close and volume are known at its close.
    """

    def __init__(self, name="QuietHoursScaledReversal", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def as_int(key, default, low):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"QuietHoursScaledReversalComponent: {key} must be an integer >= {low}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"QuietHoursScaledReversalComponent: {key} must be an integer >= {low}, got {v!r}")
            if iv != v or iv < low:
                raise ValueError(f"QuietHoursScaledReversalComponent: {key} must be an integer >= {low}, got {v!r}")
            return iv

        self.period = as_int("period", 4, 1)
        self.window = as_int("window", 720, 1)
        self.days = as_int("days", 30, 1)
        self.step = as_int("step", 24, 2)
        if self.period > self.step:
            raise ValueError(
                f"QuietHoursScaledReversalComponent: period must be <= step, got {self.period} > {self.step}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        P, W, D, S = self.period, self.window, self.days, self.step
        close = data['close'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        n = len(close)
        cw = close[n - W - P:]
        base = vol[n - S * D - P: n - P]
        if np.isnan(cw).any() or np.isnan(base).any() or not (cw > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = cw[P:] / cw[:-P] - 1.0
        m = float(np.mean(np.abs(rets)))
        r = float(rets[-1])
        slot = base.reshape(D, S)[:, :P]
        vb = float(np.mean(base))
        vs = float(np.mean(slot))
        if not vb > 0 or not vs > 0:
            self._raw_value = float("nan")
        elif m == 0:
            self._raw_value = 0.0
        else:
            self._raw_value = float(-(r / m) * vb / vs)
        self.confidence = 1.0
        self.debug_info = {'return': r, 'mean_abs_return': m, 'base_volume': vb, 'slot_volume': vs}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.window + self.period, self.step * self.days + self.period)
```

```python hand
def hand(df, params):
    P = int(params.get("period", 4))
    W = int(params.get("window", 720))
    D = int(params.get("days", 30))
    S = int(params.get("step", 24))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    # closes used: t-W-P+1 .. t
    for i in range(t - W - P + 1, t + 1):
        if c[i] != c[i] or not c[i] > 0:
            return float("nan")
    total = 0.0
    for i in range(t - W + 1, t + 1):
        total += abs(c[i] / c[i - P] - 1.0)
    m = total / W
    R = c[t] / c[t - P] - 1.0
    # base: bars t-S*D-P+1 .. t-P
    bsum = 0.0
    for i in range(t - S * D - P + 1, t - P + 1):
        if v[i] != v[i]:
            return float("nan")
        bsum += v[i]
    vb = bsum / (S * D)
    # slot: same P clock hours on each prior day
    ssum = 0.0
    cnt = 0
    for k in range(1, D + 1):
        for j in range(P):
            ssum += v[t - S * k - j]
            cnt += 1
    vs = ssum / cnt
    if not vb > 0 or not vs > 0:
        return float("nan")
    if m == 0:
        return 0.0
    return -(R / m) * vb / vs
```

classing: {"information": "price + volume", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the period-bar move, negated, in usual period-bar moves, times the days' mean volume over the habitual mean volume of the move's own clock hours"}

checks:
QuietHoursScaledReversalComponent: every check passed
the bot's suite: = 1845 passed, 16 skipped, 76 deselected, 97237 warnings in 505.55s (0:08:25) ==
