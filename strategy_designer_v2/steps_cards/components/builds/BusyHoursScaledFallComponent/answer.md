# BusyHoursScaledFallComponent: n1217_hour_run | 133-03.b1.g3_busy-hour-deep-fall-rebound_1h | busy-hours scaled fall

## attempt 1

answer: built
class: BusyHoursScaledFallComponent
settings: {"period": 4, "window": 720, "days": 30, "step": 24}
reason: `QuietHoursScaledReversalComponent` uses the same windows but computes a different measure. It scales the signed reversal by the hours' habitual quietness (base over slot). The wish clips at 0 inside, keeping falls only, and weights by habitual busyness (slot over base). No setting or config step turns that reciprocal and inner clip into this product, so one new class computes it.

table: Directional components
row: | `BusyHoursScaledFallComponent` | `period` (4), `window` (720), `days` (30), `step` (24) | max(0, −(close[t] / close[t-`period`] − 1) / m) x Vs / Vb. m = mean over i = t-`window`+1 .. t of abs(close[i] / close[i-`period`] − 1), the overlapping `period`-bar returns ending at each of the last `window` bars, bar t included. Vs = mean of volume over the slot bars t-`step`·k-`period`+1 .. t-`step`·k, k = 1 .. `days`: the move's own `period` clock hours, on each of the `days` prior days. Vb = mean(volume[t-`step`·`days`-`period`+1 .. t-`period`]), the `days` x `step` bars of those days. The fall factor is 0 when m = 0. On 1h bars at the defaults: max(0, −(close[t]/close[t-4] − 1)) / m720 x (mean volume of bars t-24k-3 .. t-24k, k = 1..30) / (mean volume of bars t-723 .. t-4) | 0 and up, never negative; no direction of its own, grows with a fall. It is 0 when the `period`-bar return is 0 or positive. The fall factor is at most `window`, because today's return is among those averaged in m. The volume factor is above 0 and at most `step`/`period` (6 at the defaults), because the slot bars lie inside the base. It is 1 when those hours habitually trade the days' average volume, and it grows as they are habitually busier | graded | usual `period`-bar moves x ratio of mean volumes (slot hours over days) | max(`window` + `period`, `step` x `days` + `period`) (724) | close (last `window` + `period` rows), volume (bars t-`step`·`days`-`period`+1 .. t-`period`). A NaN among them gives NaN, whatever the sign of the move. A close not above 0 there gives NaN (never on real bars), and so does a base mean volume not above 0 (never on real bars). m = 0 gives 0 (never on real bars; the move is then 0 too). These settings raise when the component is built: `period` not an integer >= 1, `window` not an integer >= 1, `days` not an integer >= 1, `step` not an integer >= 2, `period` > `step` | stateless. Hours are counted in bars, not read from the timestamp, as in `HourVolumeProfileComponent`: on 1h bars with no missing bars, `step` 24 gives the UTC hours. Today's bars t-`period`+1 .. t are not read for volume, so the profile is habitual. It equals max(0, −`MeanAbsScaledReturnComponent` (`period`, `window`)) x a `period`-slot `HourVolumeProfileComponent`. It is not `QuietHoursScaledReversalComponent`, whose volume factor is the inverse and whose move is not clipped. No config step multiplies two components, hence the class. It is continuous in the closes and volumes, and exactly 0 whenever the window did not fall. One-sided, a busy-hour-fall (rebound) reading. No `scaling_factor`: scale it with transforms |

```python class
class BusyHoursScaledFallComponent(SubStrategyComponent):
    """
    The fall over the last `period` bars in usual `period`-bar moves, weighted by how busy those clock hours habitually trade:

        R  = close[t] / close[t-period] - 1
        m  = mean over i = t-window+1 .. t of abs(close[i] / close[i-period] - 1)     (bar t included)
        F  = max(0, -R / m)        (0 when m = 0)
        Vs = mean of volume over the slot bars t-step*k-period+1 .. t-step*k, k = 1 .. days
        Vb = mean(volume[t-step*days-period+1 .. t-period])
        raw_value = F * Vs / Vb

    Range: 0 and up, never negative. It is 0 when the period-bar return is 0 or positive and grows with the fall.
    F is at most `window`. Vs / Vb is above 0 and at most step / period, because the slot bars lie inside the base.
    Vs / Vb is 1 when the move's hours habitually trade the days' average volume.
    Warm-up: max(window + period, step * days + period) rows, bar t included (724 at the defaults).
    NaN: a NaN close in the last window + period rows, or a NaN volume in bars t-step*days-period+1 .. t-period,
    gives NaN whatever the sign of the move. A close not above 0 there gives NaN, and so does a base mean volume
    not above 0 (neither is seen on real bars). m = 0 gives 0.
    Hours are counted in bars, not read from the timestamp.

    WHY THIS CANNOT LEAK: it reads the closes of the last window + period rows and the volumes of rows
    t-step*days-period+1 .. t-period, all at or before bar t, the last row of data.
    """

    def __init__(self, name="BusyHoursScaledFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int(key, default, minimum):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"BusyHoursScaledFallComponent: {key} must be an integer >= {minimum}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"BusyHoursScaledFallComponent: {key} must be an integer >= {minimum}, got {v!r}")
            if iv != v or iv < minimum:
                raise ValueError(f"BusyHoursScaledFallComponent: {key} must be an integer >= {minimum}, got {v!r}")
            return iv

        self.period = _int("period", 4, 1)
        self.window = _int("window", 720, 1)
        self.days = _int("days", 30, 1)
        self.step = _int("step", 24, 2)
        if self.period > self.step:
            raise ValueError(
                f"BusyHoursScaledFallComponent: period must be <= step, got {self.period} > {self.step}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        n = len(close)
        t = n - 1
        p, w, d, s = self.period, self.window, self.days, self.step

        c = close[n - (w + p):]
        base = vol[t - s * d - p + 1: t - p + 1]
        if np.isnan(c).any() or np.isnan(base).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = c[p:] / c[:-p] - 1.0
        m = float(np.mean(np.abs(rets)))
        r = float(rets[-1])
        vb = float(base.mean())
        if not vb > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        slots = []
        for k in range(1, d + 1):
            slots.append(vol[t - s * k - p + 1: t - s * k + 1])
        vs = float(np.concatenate(slots).mean())
        f = max(0.0, -r / m) if m > 0 else 0.0
        self._raw_value = float(f * vs / vb)
        self.confidence = 1.0
        self.debug_info = {'return': r, 'mean_abs_return': m, 'fall_factor': f,
                           'slot_volume': vs, 'base_volume': vb}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.window + self.period, self.step * self.days + self.period)
```

```python hand
def hand(df, params):
    p = int(params.get("period", 4))
    w = int(params.get("window", 720))
    d = int(params.get("days", 30))
    s = int(params.get("step", 24))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    # closes used: bars t-w-p+1 .. t
    for i in range(t - w - p + 1, t + 1):
        x = c[i]
        if x != x or not x > 0:
            return float("nan")
    # volumes used: the base, bars t-s*d-p+1 .. t-p (the slots lie inside it)
    base_sum = 0.0
    base_n = 0
    for i in range(t - s * d - p + 1, t - p + 1):
        x = v[i]
        if x != x:
            return float("nan")
        base_sum += x
        base_n += 1
    vb = base_sum / base_n
    if not vb > 0:
        return float("nan")

    # usual move: mean abs p-bar return ending at each of the last w bars
    total = 0.0
    for i in range(t - w + 1, t + 1):
        total += abs(c[i] / c[i - p] - 1.0)
    m = total / w
    r = c[t] / c[t - p] - 1.0
    if m > 0:
        f = -r / m
        if f < 0:
            f = 0.0
    else:
        f = 0.0

    # slot bars: the move's p clock hours on each of the d prior days
    slot_sum = 0.0
    slot_n = 0
    for k in range(1, d + 1):
        for j in range(p):
            slot_sum += v[t - s * k - j]
            slot_n += 1
    vs = slot_sum / slot_n
    return f * vs / vb
```

classing: {"information": "price + volume", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the period-bar fall in usual period-bar moves, clipped at 0, times the mean volume of the move's clock-hour slots on the prior days over the mean volume of those days"}

checks:
BusyHoursScaledFallComponent: every check passed
the bot's suite: = 1846 passed, 16 skipped, 76 deselected, 97237 warnings in 593.25s (0:09:53) ==
