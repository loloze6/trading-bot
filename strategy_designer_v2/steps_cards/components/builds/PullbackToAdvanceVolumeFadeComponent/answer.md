# PullbackToAdvanceVolumeFadeComponent: loop20261203b_r05_run | 102-02_thinning-pullback-volume-rebound_1d | VolumeFadeSinceHighComponent

## attempt 1

answer: built
class: PullbackToAdvanceVolumeFadeComponent
settings: {"period": 10, "source": "close", "statistic": "log_slope"}
reason: The volume fade since the window's high is already measured by `PullbackToAdvanceVolumeFadeComponent`, but only as the log ratio of advance volume to pullback volume, from the highest *high*. The wish uses another statistic (the least-squares slope of ln(volume) over bars k .. t) from another anchor (the highest *close*). By rule 1 that is the same measure, so the class is rewritten with two new settings, `source` and `statistic`, whose defaults keep today's output.

table: Directional components
row: | `PullbackToAdvanceVolumeFadeComponent` | `period` (10), `advance_period` (10), `source` ("high"), `statistic` ("log_ratio") | h = the bar of the highest X[i], i = t-`period`+1 .. t (the most recent one on a tie), X = high (`source` "high") or close (`source` "close"). `statistic` "log_ratio": when h < t, ln(mean(volume[h-`advance_period`+1 .. h]) / mean(volume[h+1 .. t])); when h = t, 0.0. `statistic` "log_slope": when t − h >= 2, −c, where c = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)² is the least-squares slope of y = ln(volume[h+x]) on x = 0 .. t−h; when t − h < 2, 0.0. With `period` 10, "close", "log_slope": minus the slope of ln(volume) against the bar index over bars k .. t, k being the most recent highest close of the last 10 | unbounded, signed; no direction. 0 on a bar that makes the window's high (and, with "log_slope", on the bar after it). Positive and growing as volume since the high fades ("log_ratio": the pullback bars trade lighter than the advance bars into the high; "log_slope": volume falls faster per bar since the high). Negative as it rises | graded | "log_ratio": natural log of a volume ratio (advance over pullback). "log_slope": natural log of volume per bar (decay rate) | `period` + `advance_period` − 1 with "log_ratio" (19); `period` with "log_slope" (10 at the wished settings) | high ("high") or close ("close") over the last `period` rows. Volume over bars h-`advance_period`+1 .. t ("log_ratio", read only when h < t) or bars h .. t ("log_slope", read only when t − h >= 2). A NaN in the X window gives NaN. A NaN volume among those read gives NaN. A mean volume not above 0 ("log_ratio") or a volume not above 0 ("log_slope") gives NaN (never on real bars). These settings raise when the component is built: `period` < 2, `advance_period` < 1, `source` other than "high" or "close", `statistic` other than "log_ratio" or "log_slope" | stateless. `source` "high" with `statistic` "log_ratio" (the defaults) is the original output, unchanged. "close" anchors the fade on the window's highest close. "log_slope" fits every volume from the high bar (included) to bar t on a log scale, so it gives the per-bar rate of exponential decay since the high. `advance_period` is read only by "log_ratio". The value is continuous in the volumes. It jumps to 0 when bar t makes a new window high (and stays 0 one more bar with "log_slope"), and it jumps when the high bar h changes. Not `DownStreakVolumeFadeComponent` (the current down-close run only). On 1d bars the wished settings give the daily rate at which log volume has fallen since the most recent 10-day closing high. No `scaling_factor`: scale it with transforms |

```python class
class PullbackToAdvanceVolumeFadeComponent(SubStrategyComponent):
    """
    The fade of volume since the window's high, on every bar:

        X = high (source "high", default) or close (source "close")
        h = the bar of the highest X[i], i = t - period + 1 .. t  (the most recent one on a tie)
        statistic = "log_ratio" (default):
            h < t:  raw_value = ln( mean(volume[h - advance_period + 1 .. h]) / mean(volume[h + 1 .. t]) )
            h = t:  raw_value = 0.0
        statistic = "log_slope":
            t - h >= 2:  raw_value = -c,  c = sum((x - xm)(y - ym)) / sum((x - xm)^2),
                         y = ln(volume[h + x]), x = 0 .. t - h  (least-squares slope of log volume on bar index)
            t - h < 2:   raw_value = 0.0

    The defaults (source "high", statistic "log_ratio") give the original output, unchanged.
    Range: unbounded, signed, no direction. 0 on the bar that makes the window's high (and, with "log_slope",
    on the bar after it). Positive and growing as volume fades after the high, negative as it rises.
    Warm-up: period + advance_period - 1 rows with "log_ratio"; period rows with "log_slope" (bar t included).

    WHY THIS CANNOT LEAK: it reads only the `high` (or `close`) column over the last period rows and the `volume`
    column over bars h - advance_period + 1 .. t ("log_ratio") or h .. t ("log_slope"), all at or before bar t,
    the last row of data; every value is known at its bar's close.

    NaN: a NaN in the X window gives NaN. A NaN volume among the volumes read gives NaN. A mean volume not
    above 0 ("log_ratio"), or a volume not above 0 ("log_slope"), gives NaN (never on real bars).
    Building the component raises for period < 2, advance_period < 1, a source other than "high" or "close",
    or a statistic other than "log_ratio" or "log_slope".
    """

    def __init__(self, name="PullbackToAdvanceVolumeFade", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 10))
        if self.period < 2:
            raise ValueError(f"PullbackToAdvanceVolumeFadeComponent: period must be >= 2, got {self.period}")
        self.advance_period = int(self.parameters.get("advance_period", 10))
        if self.advance_period < 1:
            raise ValueError(
                f"PullbackToAdvanceVolumeFadeComponent: advance_period must be >= 1, got {self.advance_period}")
        self.source = self.parameters.get("source", "high")
        if self.source not in ("high", "close"):
            raise ValueError(
                f"PullbackToAdvanceVolumeFadeComponent: source must be 'high' or 'close', got {self.source!r}")
        self.statistic = self.parameters.get("statistic", "log_ratio")
        if self.statistic not in ("log_ratio", "log_slope"):
            raise ValueError(
                "PullbackToAdvanceVolumeFadeComponent: statistic must be 'log_ratio' or 'log_slope', "
                f"got {self.statistic!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        t = n - 1
        x = data[self.source].astype(float).to_numpy()[-self.period:]
        self.confidence = 1.0
        if np.isnan(x).any():
            self._raw_value = float("nan")
            return
        offset = int(np.flatnonzero(x == x.max())[-1])
        h = n - self.period + offset
        vol = data["volume"].astype(float).to_numpy()
        if self.statistic == "log_ratio":
            if h == t:
                value = 0.0
            else:
                adv = vol[h - self.advance_period + 1:h + 1]
                pull = vol[h + 1:]
                if np.isnan(adv).any() or np.isnan(pull).any():
                    value = float("nan")
                else:
                    a = float(adv.mean())
                    p = float(pull.mean())
                    value = float(np.log(a / p)) if (a > 0 and p > 0) else float("nan")
        else:
            if t - h < 2:
                value = 0.0
            else:
                v = vol[h:]
                if np.isnan(v).any() or (v <= 0).any():
                    value = float("nan")
                else:
                    y = np.log(v)
                    xs = np.arange(len(v), dtype=float)
                    dx = xs - xs.mean()
                    c = float((dx * (y - y.mean())).sum() / (dx * dx).sum())
                    value = -c
        self._raw_value = float(value)
        self.debug_info = {'high_bar_offset_from_t': t - h, 'source': self.source, 'statistic': self.statistic}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.statistic == "log_slope":
            return self.period
        return self.period + self.advance_period - 1
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 10))
    a = int(params.get("advance_period", 10))
    src = params.get("source", "high")
    stat = params.get("statistic", "log_ratio")
    xs = [float(v) for v in list(df[src])]
    vol = [float(v) for v in list(df["volume"])]
    t = len(xs) - 1
    window = [xs[i] for i in range(t - p + 1, t + 1)]
    for v in window:
        if v != v:
            return float("nan")
    best = window[0]
    for v in window:
        if v > best:
            best = v
    h = t - p + 1
    for i in range(t - p + 1, t + 1):
        if xs[i] == best:
            h = i  # keep the most recent on a tie
    if stat == "log_ratio":
        if h == t:
            return 0.0
        adv = [vol[i] for i in range(h - a + 1, h + 1)]
        pull = [vol[i] for i in range(h + 1, t + 1)]
        for v in adv + pull:
            if v != v:
                return float("nan")
        ma = sum(adv) / len(adv)
        mp = sum(pull) / len(pull)
        if not (ma > 0 and mp > 0):
            return float("nan")
        return math.log(ma / mp)
    # log_slope
    if t - h < 2:
        return 0.0
    seg = [vol[i] for i in range(h, t + 1)]
    for v in seg:
        if v != v or not v > 0:
            return float("nan")
    ys = [math.log(v) for v in seg]
    m = len(ys)
    xbar = (m - 1) / 2.0
    ybar = sum(ys) / m
    num = 0.0
    den = 0.0
    for k in range(m):
        num += (k - xbar) * (ys[k] - ybar)
        den += (k - xbar) * (k - xbar)
    return -(num / den)
```

classing: {"information": "price + volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "minus the per-bar slope of log volume since the most recent highest close of the last 10 bars: how fast volume dries up in the pullback from the high"}

checks:
PullbackToAdvanceVolumeFadeComponent: every check passed
the bot's suite: = 1700 passed, 16 skipped, 75 deselected, 95636 warnings in 168.88s (0:02:48) ==
