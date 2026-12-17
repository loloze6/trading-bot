# QuietHourLogReturnComponent: n1217_hour_run | 133-01_quiet-hour-rise-reverses_1h | QuietHoursReturn

## attempt 1

answer: built
class: QuietHourLogReturnComponent
settings: {"days": 30, "step": 24}
reason: No component sums returns over only the bars whose hour slot is habitually quiet. `HourVolumeProfileComponent` gives the volume profile of one slot only, and nothing gates returns by that profile across the 24 hours. The new class is one measure on price and volume: the log rise made in the quiet hours, with the profile built as in `HourVolumeProfileComponent`.

table: Directional components
row: | `QuietHourLogReturnComponent` | `days` (30), `step` (24) | sum of ln(close[i] / close[i-1]) over the bars i in t-`step`+1 .. t whose slot profile P(i) is strictly below the median of the `step` profiles. P(i) = mean(volume[i-`step`·m], m = 0 .. `days`-1) / mean(volume[t-`days`·`step`+1 .. t]), so every slot is read over the same `days` x `step` bars ending at bar t. On 1h bars at the defaults: the summed hourly log return of the last 24 hours, counting only the hours whose 30-day mean volume is below the median hour's | unbounded, signed; positive when the quiet hours rose, negative when they fell; 0 when no slot is below the median (all equal) or when the quiet hours netted 0; at most the sum of the absolute log returns of the window in size | graded | natural log return | max(`days` x `step`, `step` + 1) (720) | close (last `step` + 1 rows), volume (last `days` x `step` rows). A NaN close or volume among them gives NaN, and so does a close not above 0 or a base mean volume not above 0 (never on real bars). These settings raise when the component is built: `days` not an integer >= 1, `step` not an integer >= 2 | stateless. Hours are counted in bars, not read from the timestamp, as in `HourVolumeProfileComponent`: `step` 24 on 1h bars is the UTC hour when there are no missing bars. Each bar of the window is one slot, so with an even `step` about half the bars count. A slot tied with the median is not quiet. The value is continuous in the closes. It steps when a slot's profile crosses the median, because that bar's return then enters or leaves the sum. Bar t's volume is in its own slot's profile and in the base. `negate` gives the reversal reading. No `scaling_factor`: scale it with transforms |

```python class
class QuietHourLogReturnComponent(SubStrategyComponent):
    """
    The log return made in the habitually quiet hours of the last day, on every bar:

        S = step, D = days, t = the last row of data
        W = volume[t - D*S + 1 .. t]                                  (bar t included)
        base = mean(W)
        for each bar i in t-S+1 .. t (one bar per slot):
            P(i) = mean(volume[i - S*m], m = 0 .. D-1) / base         (the slot's habitual volume, all inside W)
        med = median of the S values P(i)                             (average of the two middle values for even S)
        raw_value = sum of ln(close[i] / close[i-1]) over the bars i in t-S+1 .. t with P(i) < med

    Range and sign: unbounded, signed like the quiet hours' net move; positive when they rose, negative when they
    fell, 0 when no slot is strictly below the median. Its size is at most the sum of abs log returns of the window.
    Graded: continuous in the closes; it steps when a slot's profile crosses the median.
    Warm-up: max(D*S, S+1) rows, bar t included (720 at the defaults).
    NaN: a NaN close among the last S+1 rows or a NaN volume among the last D*S rows gives NaN; a close not above 0
    there, or a base mean not above 0, gives NaN (never on real bars).
    Building the component raises for a days that is not an integer >= 1 or a step that is not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last S+1 rows and the `volume` column of the last
    D*S rows of data, all at or before bar t (the last row); each bar's close and volume are known at its close.
    """

    def __init__(self, name="Quiet hour log return", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        d = self.parameters.get("days", 30)
        s = self.parameters.get("step", 24)
        for label, val, lo in (("days", d, 1), ("step", s, 2)):
            if isinstance(val, bool):
                raise ValueError(f"QuietHourLogReturnComponent: {label} must be an integer >= {lo}, got {val!r}")
            try:
                iv = int(val)
            except (TypeError, ValueError):
                raise ValueError(f"QuietHourLogReturnComponent: {label} must be an integer >= {lo}, got {val!r}")
            if iv != val or iv < lo:
                raise ValueError(f"QuietHourLogReturnComponent: {label} must be an integer >= {lo}, got {val!r}")
        self.days = int(d)
        self.step = int(s)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        D, S = self.days, self.step
        n = len(data)
        vw = data["volume"].astype(float).to_numpy()[n - D * S:]
        c = data["close"].astype(float).to_numpy()[n - S - 1:]
        if np.isnan(vw).any() or np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        base = float(vw.mean())
        if not base > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        # slot j (0 .. S-1) is bar t-S+1+j; its D bars are vw[j], vw[j+S], ..., vw[j+(D-1)S]
        prof = np.array([float(vw[j::S].mean()) / base for j in range(S)])
        med = float(np.median(prof))
        rets = np.log(c[1:] / c[:-1])  # rets[j] is the return of bar t-S+1+j
        quiet = prof < med
        self._raw_value = float(rets[quiet].sum()) if quiet.any() else 0.0
        self.confidence = 1.0
        self.debug_info = {"median_profile": med, "quiet_bars": int(quiet.sum())}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.days * self.step, self.step + 1)
```

```python hand
def hand(df, params):
    import math
    D = int(params.get("days", 30))
    S = int(params.get("step", 24))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    base_vols = [v[t - i] for i in range(D * S)]
    closes = [c[t - i] for i in range(S + 1)]
    for x in base_vols + closes:
        if x != x:
            return float("nan")
    for x in closes:
        if not x > 0:
            return float("nan")
    total_v = 0.0
    for x in base_vols:
        total_v = total_v + x
    base = total_v / len(base_vols)
    if not base > 0:
        return float("nan")
    # profile of the slot of bar t-k, k = 0 .. S-1: same slot every S bars, D days back
    prof = []
    for k in range(S):
        s = 0.0
        for m in range(D):
            s = s + v[t - k - S * m]
        prof.append((s / D) / base)
    srt = sorted(prof)
    if S % 2 == 1:
        med = srt[S // 2]
    else:
        med = (srt[S // 2 - 1] + srt[S // 2]) / 2.0
    total = 0.0
    for k in range(S):
        if prof[k] < med:
            total = total + math.log(c[t - k] / c[t - k - 1])
    return total
```

classing: {"information": "price + volume", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the summed one-bar log return of the last step bars, counting only bars whose hour slot's habitual volume (over days days) is below the median slot's"}

checks:
QuietHourLogReturnComponent: every check passed
the bot's suite: = 1843 passed, 16 skipped, 76 deselected, 97237 warnings in 495.10s (0:08:15) ==
