# QuietStretchFallInUsualMovesComponent: n1217_hour_run | 133-02_quiet-hour-fall-rebounds_1h | QuietStretchFallInUsualMoves

## attempt 1

answer: built
class: QuietStretchFallInUsualMovesComponent
settings: {"days": 30, "step": 24, "vol_period": 168}
reason: No component measures the fall over the current run of consecutive habitually quiet hours. `QuietHourLogReturnComponent` sums the quiet slots' log returns over the whole `step` window, whether or not they are consecutive, and does not scale by the usual move. `HourVolumeProfileComponent` gives one slot's profile, not a run or a fall. A new class reads both columns of the coin's own bars and computes the measure exactly.

table: Directional components
row: | `QuietStretchFallInUsualMovesComponent` | `days` (30), `step` (24), `vol_period` (168) | max(0, −(close[t] / close[t-n] − 1)) / s. Q(c) = mean(volume[t-c-`step`·m], m = 0 .. `days`-1) is the slot mean of bar t-c, c = 0 .. `step`-1, so every slot is read over the same `days` x `step` bars ending at bar t. Bar t-c is quiet when Q(c) < the median of the `step` slot means (the average of the two middle values for an even `step`). n = the number of consecutive quiet bars ending at t (bar t included). s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t. 0 when n = 0 or s = 0 | 0 and up, unbounded above, never negative; grows with a fall. It is 0 when bar t is not a quiet hour, and 0 when the run did not fall. It grows with the run's fall in usual one-bar moves. n is at most `step`/2 because a slot must be strictly below the median | graded | usual one-bar moves | max(`days` x `step`, max(`vol_period`, `step`) + 1) (720) | volume (last `days` x `step` rows), close (last max(`vol_period`, `step`) + 1 rows). A NaN among those values gives NaN. A close not above 0 among them gives NaN (never on real bars). s = 0 gives 0 (never on real bars). These settings raise when the component is built: `days` not an integer >= 1, `step` not an integer >= 2, `vol_period` not an integer >= 2 | stateless. Hours are counted in bars, not read from the timestamp, as in `QuietHourLogReturnComponent`: on 1h bars with no missing bars, `step` 24 is the UTC hour. Its quiet test is that component's: comparing the slot means is comparing its profiles, which share one base. A slot tied with the median is not quiet. Bar t's volume is in its own slot's mean. The value is continuous in the closes while the run lasts. It drops to 0 on the first habitually busy hour, and it steps when a slot crosses the median. One-sided, a quiet-hour-fall (rebound) reading. No `scaling_factor`: scale it with transforms |

```python class
class QuietStretchFallInUsualMovesComponent(SubStrategyComponent):
    """
    The fall over the current run of consecutive habitually quiet hours ending at bar t, in usual one-bar moves:

        Q(c) = mean(volume[t - c - step*m], m = 0 .. days-1),  c = 0 .. step-1   (the slot mean of bar t-c;
               every slot is read over the same days x step bars ending at bar t)
        bar t-c is quiet when Q(c) < median(Q(0) .. Q(step-1))   (the average of the two middle values for an even step)
        n = the number of consecutive quiet bars ending at t (bar t included)
        s = std (ddof 1) of the vol_period one-bar returns close[j] / close[j-1] - 1, j = t-vol_period+1 .. t
        raw_value = max(0, -(close[t] / close[t-n] - 1)) / s;  0 when n = 0 or s = 0

    Range: 0 and up, unbounded above, never negative; it grows with a fall. It is 0 when bar t is not a quiet hour or
    the run did not fall. n is at most step/2, because a slot must be strictly below the median.
    Warm-up: max(days * step, max(vol_period, step) + 1) rows (720 at the defaults).
    NaN: a NaN volume in the last days * step rows, or a NaN close in the last max(vol_period, step) + 1 rows, gives
    NaN. A close not above 0 there gives NaN (never on real bars). s = 0 gives 0.
    Building the component raises for days not an integer >= 1, step not an integer >= 2, or vol_period not an
    integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the last days * step rows and the `close` column of
    the last max(vol_period, step) + 1 rows, all at or before bar t (the last row of data).
    """

    def __init__(self, name="QuietStretchFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int(key, default, low):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"QuietStretchFallInUsualMovesComponent: {key} must be an integer >= {low}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"QuietStretchFallInUsualMovesComponent: {key} must be an integer >= {low}, got {v!r}")
            if iv != v or iv < low:
                raise ValueError(f"QuietStretchFallInUsualMovesComponent: {key} must be an integer >= {low}, got {v!r}")
            return iv

        self.days = _int("days", 30, 1)
        self.step = _int("step", 24, 2)
        self.vol_period = _int("vol_period", 168, 2)
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        nrows = len(data)
        vrows = data['volume'].astype(float).to_numpy()[nrows - self.days * self.step:]
        crow_count = max(self.vol_period, self.step) + 1
        crows = data['close'].astype(float).to_numpy()[nrows - crow_count:]
        if np.isnan(vrows).any() or np.isnan(crows).any() or not (crows > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        # column k of the (days, step) grid holds the bars of the slot of bar t-(step-1-k)
        slot_means = vrows.reshape(self.days, self.step).mean(axis=0)
        med = float(np.median(slot_means))
        n = 0
        for k in range(self.step - 1, -1, -1):
            if slot_means[k] < med:
                n += 1
            else:
                break
        rets = crows[-self.vol_period:] / crows[-self.vol_period - 1:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        if n == 0 or not s > 0:
            value = 0.0
        else:
            c_t = float(crows[-1])
            c_0 = float(crows[-1 - n])
            value = max(0.0, -(c_t / c_0 - 1.0)) / s
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'run_length': n, 'median_slot_volume': med, 'std': s}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.days * self.step, max(self.vol_period, self.step) + 1)
```

```python hand
def hand(df, params):
    import math
    days = int(params.get("days", 30))
    step = int(params.get("step", 24))
    vp = int(params.get("vol_period", 168))
    v = [float(x) for x in list(df["volume"])]
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    for i in range(t - days * step + 1, t + 1):
        if v[i] != v[i]:
            return float("nan")
    for i in range(t - max(vp, step), t + 1):
        if c[i] != c[i] or not c[i] > 0:
            return float("nan")
    # slot mean of bar t-k, over that bar and the same slot on the previous days-1 days
    q = []
    for k in range(step):
        total = 0.0
        for m in range(days):
            total += v[t - k - step * m]
        q.append(total / days)
    srt = sorted(q)
    if step % 2 == 1:
        med = srt[step // 2]
    else:
        med = (srt[step // 2 - 1] + srt[step // 2]) / 2.0
    # the run of quiet bars ending at t
    n = 0
    while n < step and q[n] < med:
        n += 1
    # the usual one-bar move
    r = []
    for j in range(t - vp + 1, t + 1):
        r.append(c[j] / c[j - 1] - 1.0)
    mu = sum(r) / len(r)
    var = 0.0
    for x in r:
        var += (x - mu) ** 2
    s = math.sqrt(var / (len(r) - 1))
    if n == 0 or not s > 0:
        return 0.0
    fall = -(c[t] / c[t - n] - 1.0)
    if fall < 0:
        fall = 0.0
    return fall / s
```

classing: {"information": "price + volume", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the fall over the current run of consecutive habitually low-volume hours ending at bar t, in usual one-bar moves; 0 outside such a run"}

checks:
QuietStretchFallInUsualMovesComponent: every check passed
the bot's suite: = 1844 passed, 16 skipped, 76 deselected, 97237 warnings in 490.22s (0:08:10) ==
