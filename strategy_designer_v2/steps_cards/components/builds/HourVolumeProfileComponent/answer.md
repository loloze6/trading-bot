# HourVolumeProfileComponent: n1217_hour_run | 133-01_quiet-hour-rise-reverses_1h | HourOfDayVolumeProfile

## attempt 1

answer: built
class: HourVolumeProfileComponent
settings: {"days": 30, "step": 24, "lag": -1}
reason: No component of the catalogue computes a habitual volume level by hour. `SameWeekdayVolumeRatioComponent` sets bar t's own volume against its same-slot past, and `HourOfDayComponent` reads only the clock. This class divides the mean volume of the target hour's slot over the last N days by the mean volume of all bars of those same N days.

table: Regime measures
row: | `HourVolumeProfileComponent` | `days` (30), `step` (24), `lag` (-1) | (mean(volume[t-`lag`-`step`·k], k = 1 .. `days`)) / (mean(volume[i], i = t-`lag`-`step`·`days` .. t-`lag`-1)). The numerator holds the `days` bars that share the slot of bar t-`lag`, which is the coming bar t+1 at `lag` -1 and bar t at `lag` 0. The base holds the `days` x `step` bars of those days, each day starting on a slot bar. At the defaults on 1h bars: the mean volume of the coming bar's UTC hour over bars t-23, t-47, .. t-719, divided by the mean volume of bars t-719 .. t | above 0, up to `step` (0 to 24), never negative; no direction. It is 1 when the hour trades the days' average volume, below 1 in habitually quiet hours, and grows as the hour is habitually busier | regime measure | dimensionless (ratio of mean volumes: the slot's over all the days' bars) | `step` x `days` + `lag` + 1 (720) | volume only (bars t-`lag`-`step`·`days` .. t-`lag`-1, never after bar t because `lag` >= -1). A NaN volume among them gives NaN. A base sum not above 0 gives NaN (never on real bars). These settings raise when the component is built: `days` not an integer >= 1, `step` not an integer >= 2, `lag` not an integer >= -1 | stateless. Hours are counted in bars, not read from the timestamp: `step` 24 on 1h bars is the same UTC hour when there are no missing bars. The slot bars lie inside the base, so the value is at most `step`. Bar t's own volume enters only as a base bar at `lag` -1, and is not read at `lag` 0. It changes slowly and continuously as days roll. It is the habitual profile of an hour, not today's volume (that is `SameWeekdayVolumeRatioComponent` with `step` 24). No `scaling_factor`: scale it with transforms |

```python class
class HourVolumeProfileComponent(SubStrategyComponent):
    """
    The habitual volume of one hour of the day against the average bar of the same days:

        e    = t - lag                       (lag -1: the coming bar t+1; lag 0: bar t)
        same = volume[e - step*k], k = 1 .. days        (the bars sharing e's slot, every one at or before bar t)
        base = volume[e - step*days .. e - 1]           (the days*step bars of those days, each starting on a slot bar)
        raw_value = mean(same) / mean(base)

    At the defaults on 1h bars: the mean volume of the coming bar's UTC hour over the last 30 days
    (bars t-23, t-47, .. t-719) divided by the mean volume of bars t-719 .. t.
    Range: above 0, up to step (the slot bars are inside the base); no direction. It is 1 for an hour that trades
    the days' average volume, below 1 in habitually quiet hours, and grows as the hour is habitually busier.
    Warm-up: step*days + lag + 1 rows (720 at the defaults).
    NaN: a NaN volume among the rows read gives NaN; a base sum not above 0 gives NaN (never on real bars).
    Hours are counted in bars (step), not read from the timestamp.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of rows t-lag-step*days .. t-lag-1. Because lag >= -1,
    the last of these is at most bar t, the last row of data.
    """

    def __init__(self, name="HourVolumeProfile", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int(key, default, low):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"HourVolumeProfileComponent: {key} must be an integer >= {low}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"HourVolumeProfileComponent: {key} must be an integer >= {low}, got {v!r}")
            if iv != v or iv < low:
                raise ValueError(f"HourVolumeProfileComponent: {key} must be an integer >= {low}, got {v!r}")
            return iv

        self.days = _int("days", 30, 1)
        self.step = _int("step", 24, 2)
        self.lag = _int("lag", -1, -1)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        t = len(vol) - 1
        e = t - self.lag
        start = e - self.step * self.days
        base = vol[start:e]
        same = base[0::self.step][:self.days]
        if np.isnan(base).any():
            self._raw_value = float("nan")
        else:
            total = float(base.sum())
            if not total > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float(same.mean() / base.mean())
        self.confidence = 1.0
        self.debug_info = {'slot_mean_volume': float(np.mean(same)), 'base_mean_volume': float(np.mean(base)),
                           'lag': self.lag, 'days': self.days, 'step': self.step}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.step * self.days + self.lag + 1
```

```python hand
def hand(df, params):
    days = int(params.get("days", 30))
    step = int(params.get("step", 24))
    lag = int(params.get("lag", -1))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    e = t - lag
    # the bars of the target hour on each of the last `days` days
    same = []
    for k in range(1, days + 1):
        same.append(v[e - step * k])
    # every bar of those days: from the oldest slot bar up to the bar before e
    base = []
    i = e - step * days
    while i <= e - 1:
        base.append(v[i])
        i = i + 1
    for x in base + same:
        if x != x:
            return float("nan")
    total = 0.0
    for x in base:
        total = total + x
    if not total > 0:
        return float("nan")
    s = 0.0
    for x in same:
        s = s + x
    return (s / len(same)) / (total / len(base))
```

classing: {"information": "volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the mean volume of the target hour over the last N days as a share of the mean volume of all bars of those days: the hour's habitual activity"}

checks:
HourVolumeProfileComponent: every check passed
the bot's suite: = 1842 passed, 16 skipped, 76 deselected, 97237 warnings in 512.52s (0:08:32) ==
