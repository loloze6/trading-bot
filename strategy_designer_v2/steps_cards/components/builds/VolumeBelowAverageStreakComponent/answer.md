# VolumeBelowAverageStreakComponent: night20261210_c3_run | 126-02_calm-uptrend-quiet-run-fade_1d | LowVolumeStreakLength

## attempt 1

answer: built
class: VolumeBelowAverageStreakComponent
settings: {"period": 20, "exclude_current": 0, "max_bars": 60}
reason: No catalogue component counts a run of bars whose volume sits under its own rolling mean. `UpCloseStreakLengthComponent` and `MovingAverageAgeComponent` count runs on closes, and the volume components are ratios, not run lengths. The measure reads volume only, so a new class computes it, with the wished option to leave bar i out of its own base as `exclude_current`.

table: Regime measures
row: | `VolumeBelowAverageStreakComponent` | `period` (20), `exclude_current` (0), `max_bars` (60) | n, the number of consecutive bars i ending at t (bar t included) with volume[i] < mean(B(i)), capped at `max_bars`. B(i) = volume[i-`period`+1 .. i] (`exclude_current` 0, bar i in its own base) or volume[i-`period` .. i-1] (`exclude_current` 1, bar i excluded). n = 0 when volume[t] >= mean(B(t)) | 0 to `max_bars` (0 to 60), integers, never negative; no direction. It is 0 when bar t trades at or above its average, and grows by one for each further quiet bar in the run | regime measure | bars | `max_bars` + `period` − 1 + `exclude_current` (79) | volume only (last (warmup) rows). A NaN volume among them gives NaN. These settings raise when the component is built: `period` not an integer >= 2, `exclude_current` not 0 or 1, `max_bars` not an integer >= 1 | stateless. A tie (volume equal to its mean) ends the run. The cap binds only on a run longer than `max_bars` bars. It jumps to 0 on the first bar at or above its average, so it belongs in regime rules, like `UpCloseStreakLengthComponent`. Not `VolumeRatioComponent`, which is one bar's ratio, not a run. On 1d bars the defaults give how many days in a row volume has stayed under its 20-day mean. No `scaling_factor`: scale it with transforms |

```python class
class VolumeBelowAverageStreakComponent(SubStrategyComponent):
    """
    The length of the current run of quiet-volume bars:

        B(i) = volume[i - period + 1 .. i]   (exclude_current = 0, default: bar i in its own base)
        B(i) = volume[i - period .. i - 1]   (exclude_current = 1: bar i excluded)
        quiet(i) = volume[i] < mean(B(i))
        raw_value = n, the number of consecutive bars i = t, t-1, ... with quiet(i), capped at max_bars

    Range: 0 to max_bars, integers, never negative, no direction. It is 0 when volume[t] >= mean(B(t)),
    and it grows by one for each further quiet bar. A tie (volume equal to its mean) is not quiet.
    Warm-up: max_bars + period - 1 + exclude_current rows, bar t included.
    NaN: a NaN volume in the last (warm-up) rows gives NaN. A missing `volume` column raises.
    Building raises for a period not an integer >= 2, an exclude_current not 0 or 1, or a max_bars
    not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the last max_bars + period - 1 +
    exclude_current rows up to and including bar t (the last row of data); each bar's test uses
    that bar and earlier bars only.
    """

    def __init__(self, name="VolumeBelowAverageStreak", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 20)
        if isinstance(p, bool) or not isinstance(p, (int, np.integer)) or int(p) < 2:
            raise ValueError(f"VolumeBelowAverageStreakComponent: period must be an integer >= 2, got {p!r}")
        self.period = int(p)
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool) or ex not in (0, 1):
            raise ValueError(f"VolumeBelowAverageStreakComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        mb = self.parameters.get("max_bars", 60)
        if isinstance(mb, bool) or not isinstance(mb, (int, np.integer)) or int(mb) < 1:
            raise ValueError(f"VolumeBelowAverageStreakComponent: max_bars must be an integer >= 1, got {mb!r}")
        self.max_bars = int(mb)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        L = len(vol)
        need = self.get_required_periods()
        if np.isnan(vol[L - need:]).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = 0
        for k in range(self.max_bars):
            i = L - 1 - k
            if self.exclude_current == 0:
                base = vol[i - self.period + 1:i + 1]
            else:
                base = vol[i - self.period:i]
            if vol[i] < float(base.mean()):
                n += 1
            else:
                break
        self._raw_value = float(n)
        self.confidence = 1.0
        self.debug_info = {'run': n, 'period': self.period, 'exclude_current': self.exclude_current}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.max_bars + self.period - 1 + self.exclude_current
```

```python hand
def hand(df, params):
    period = int(params.get("period", 20))
    ex = int(params.get("exclude_current", 0))
    max_bars = int(params.get("max_bars", 60))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    first = t - (max_bars + period - 1 + ex) + 1
    for j in range(first, t + 1):
        if v[j] != v[j]:
            return float("nan")
    n = 0
    i = t
    while n < max_bars:
        if ex == 0:
            lo, hi = i - period + 1, i
        else:
            lo, hi = i - period, i - 1
        total = 0.0
        for j in range(lo, hi + 1):
            total = total + v[j]
        mean = total / period
        if v[i] < mean:
            n = n + 1
            i = i - 1
        else:
            break
    return float(n)
```

classing: {"information": "volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the number of consecutive bars, bar t included, whose volume is under its own rolling mean, capped at max_bars"}

checks:
VolumeBelowAverageStreakComponent: every check passed
the bot's suite: = 1833 passed, 16 skipped, 75 deselected, 97237 warnings in 485.00s (0:08:05) ==
