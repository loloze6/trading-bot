# DownDayVolumeShareComponent: v8_risingcalmshort_run | 133-03_shift-to-down-volume-fall_1d | DownDayVolumeShareShift

## attempt 1

answer: built
class: DownDayVolumeShareComponent
settings: {"period": 5, "prior_period": 20}
reason: `DownDayVolumeShareComponent` already computes the down-close share of a window's volume, but it has no way to subtract that share over the adjacent window before it. The shift is the same measure against an earlier window, so it becomes a new setting, `prior_period`. Its default (none) keeps today's output exactly, and the subtraction itself (no config step gives it) changes the output on every real bar.

table: Regime measures
row: | `DownDayVolumeShareComponent` | `period` (10), `form` ("share"), `prior_period` (none) | D / V, where D = sum of volume[i] over i = t-`period`+1 .. t with close[i] < close[i-1], and V = sum of volume[i] over i = t-`period`+1 .. t (bar t included). `form` "share": D / V. `form` "centred": D / V − 0.5. With `prior_period` P set (only with `form` "share"): D / V − D' / V', where D' and V' are the same sums over the adjacent earlier window i = t-`period`-P+1 .. t-`period`. With `period` 5, `prior_period` 20: D(t-4 .. t) / V(t-4 .. t) − D(t-24 .. t-5) / V(t-24 .. t-5) | "share": 0 to 1, never negative, no direction. It is 0 when no bar of the window closed down and 1 when every bar did. "centred": −0.5 to +0.5, signed. With `prior_period`: −1 to +1, signed. It is 0 when the two shares are equal, positive and growing as recent volume shifts onto down closes, and negative as it shifts off them | graded | "share": dimensionless (share of the window's volume). "centred": that share minus 0.5. With `prior_period`: a difference of two shares | `period` + 1 (11); `period` + `prior_period` + 1 with `prior_period` set (26 at the wished settings) | close (last warmup rows) and volume (last warmup − 1 rows). A NaN close or NaN volume among those gives NaN. A window total volume not above 0 gives NaN (never on real bars). These settings raise when the component is built: `period` < 1, `form` other than "share" or "centred", `prior_period` set and not an integer >= 1, `prior_period` set with `form` "centred" | stateless. `prior_period` none (the default) is the original output, unchanged with either `form`. With it set, the two windows are adjacent and do not overlap. No config step subtracts a component's earlier-window value, hence the setting. A flat bar (equal close) is not a down bar: its volume counts only in its window's total. The value is continuous in the volumes. It steps where a bar's close crosses its prior close. On 1d bars the wished settings give the down-close share of the last 5 days' volume minus that share over the 20 days before them. No `scaling_factor`: scale it with transforms |

```python class
class DownDayVolumeShareComponent(SubStrategyComponent):
    """
    Share of a window's volume traded on down closes, on every bar.

        S(a, b) = D / V over the bars i = a .. b, where
                  D = sum of volume[i] with close[i] < close[i-1]
                  V = sum of volume[i]
        form = "share" (default):    raw_value = S(t-period+1, t)
        form = "centred":            raw_value = S(t-period+1, t) - 0.5
        prior_period = P (set, form "share" only):
                                     raw_value = S(t-period+1, t) - S(t-period-P+1, t-period)

    prior_period None (default) is the original output, unchanged.
    Range: "share" 0 to 1, never negative. "centred" -0.5 to +0.5. With prior_period it is -1 to +1, signed:
    0 when the two shares are equal, positive and growing as recent volume shifts onto down closes.
    A flat bar (equal close) is not a down bar.
    Warm-up: period + 1 rows, or period + prior_period + 1 rows with prior_period set, bar t included.
    NaN: a NaN close or volume among the rows read gives NaN. A window total volume not above 0 gives NaN
    (never on real bars).

    WHY THIS CANNOT LEAK: it reads only the close and volume columns of the last period (+ prior_period) + 1
    rows of data, ending at bar t (the last row). Each is known at its bar's close.
    """

    def __init__(self, name="DownDayVolumeShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 10))
        if self.period < 1:
            raise ValueError(f"DownDayVolumeShareComponent: period must be >= 1, got {self.period}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "centred"):
            raise ValueError(f"DownDayVolumeShareComponent: form must be 'share' or 'centred', got {self.form!r}")
        pp = self.parameters.get("prior_period", None)
        if pp is not None:
            if isinstance(pp, bool):
                raise ValueError(f"DownDayVolumeShareComponent: prior_period must be an integer >= 1, got {pp!r}")
            try:
                pp_int = int(pp)
            except (TypeError, ValueError):
                raise ValueError(f"DownDayVolumeShareComponent: prior_period must be an integer >= 1, got {pp!r}")
            if pp_int != pp or pp_int < 1:
                raise ValueError(f"DownDayVolumeShareComponent: prior_period must be an integer >= 1, got {pp!r}")
            if self.form != "share":
                raise ValueError("DownDayVolumeShareComponent: prior_period needs form 'share'")
            pp = pp_int
        self.prior_period = pp
        self._raw_value = 0.0

    def _share(self, close, volume, end, length):
        # bars end-length+1 .. end (array indices); closes from end-length .. end
        c = close[end - length:end + 1]
        v = volume[end - length + 1:end + 1]
        if np.isnan(c).any() or np.isnan(v).any():
            return float("nan")
        total = float(v.sum())
        if not total > 0:
            return float("nan")
        down = c[1:] < c[:-1]
        return float(v[down].sum()) / total

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        volume = data["volume"].astype(float).to_numpy()
        t = len(close) - 1
        recent = self._share(close, volume, t, self.period)
        if self.prior_period is None:
            value = recent - (0.5 if self.form == "centred" else 0.0)
            prior = None
        else:
            prior = self._share(close, volume, t - self.period, self.prior_period)
            value = recent - prior
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"recent_share": recent, "prior_share": prior}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + (self.prior_period or 0) + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 10))
    form = params.get("form", "share")
    p = params.get("prior_period", None)
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    def share(first, last):
        down = 0.0
        total = 0.0
        for i in range(first, last + 1):
            if c[i] != c[i] or c[i - 1] != c[i - 1] or v[i] != v[i]:
                return float("nan")
            total += v[i]
            if c[i] < c[i - 1]:
                down += v[i]
        if not total > 0:
            return float("nan")
        return down / total

    recent = share(t - n + 1, t)
    if p is None:
        if form == "centred":
            return recent - 0.5
        return recent
    p = int(p)
    prior = share(t - n - p + 1, t - n)
    return recent - prior
```

classing: {"information": "price + volume", "reading": "flow", "source_of_return": "flow and liquidity", "direction": -1, "signal_form": "", "method": "one rule", "why": "the down-close share of the last period bars' volume minus that share over the adjacent prior_period bars before them"}

checks:
DownDayVolumeShareComponent: every check passed
the bot's suite: = 1841 passed, 16 skipped, 76 deselected, 97237 warnings in 424.03s (0:07:04) ==
