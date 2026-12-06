# BarsSinceLowComponent: loop20261203b_r09_run | 105-02_fresh-lowest-close-rebound_1d | BarsSinceLowestCloseComponent

## attempt 1

answer: built
class: BarsSinceLowComponent
settings: {"period": 30, "max_bars": 30, "source": "close"}
reason: `BarsSinceLowComponent` already measures how recent the window's lowest value is. It reads only the `low` column, and the bar of the lowest close often differs from the bar of the lowest low on real bars. The base is therefore a new setting `source` on the same class, with default "low" keeping today's output. At `period` 30 and `max_bars` 30 it gives 30 − k, which is 30 on the bar that sets the lowest close.

table: Regime measures
row: | `BarsSinceLowComponent` | `period` (30), `max_bars` (30), `source` ("low") | max(0, `max_bars` − k). k = t − j, where j is the bar of the lowest X among X[t-`period`+1 .. t], bar t included. X is low[i] with `source` "low" and close[i] with `source` "close". On a tie, j is the most recent such bar. k = 0 when bar t holds the low. With `period` 30, `max_bars` 30, `source` "close": 30 − k, k = the bars since the most recent lowest of the last 30 closes | min(`max_bars`, max(0, `max_bars` − `period` + 1)) to `max_bars`, integers, never negative, no direction. At the defaults it runs 1 to 30, because a low inside a 30-bar window is at most 29 bars old. It is `max_bars` on the bar of a fresh `period`-bar low and falls by one each bar after it. It reaches 0 only when `max_bars` < `period` | regime measure | bars | `period` (30) | low (`source` "low") or close (`source` "close") only, over the last `period` rows. A NaN among them gives NaN. These settings raise when the component is built: `period` not an integer >= 1, `max_bars` not an integer >= 1, `source` other than "low" or "close" | Stateless. `source` "low" (default) is the original output, unchanged. "close" dates the window's lowest close instead of its lowest intraday low; no config step gives it, hence the setting. It is the low-side counterpart in spirit of `BarsSinceHighComponent`, but it does not need the low to beat bars before the window. It jumps up to `max_bars` when a new low is set, and it jumps down when the old low leaves the window and an older-in-window low takes over. It is for regime rules. On 1d bars the wished settings give 30 on the day of a fresh 30-day closing low, one less each day after it. No `scaling_factor` |

```python class
class BarsSinceLowComponent(SubStrategyComponent):
    """
    How recent the window's lowest value is, on every bar:

        X = low  (source "low", default)  or  close  (source "close")
        j = the bar of the lowest X among X[t-period+1 .. t] (bar t included); on a tie, the most recent such bar
        k = t - j                   (0 when bar t holds the low)
        raw_value = max(0, max_bars - k)

    With period 30, max_bars 30, source "close": 30 - k, k being the bars since the most recent lowest of the
    last 30 closes (30 on the day of a fresh 30-day closing low, one less each day after it).
    Range: integers from min(max_bars, max(0, max_bars - period + 1)) to max_bars, never negative, no direction;
    1 to 30 at the defaults (a low inside a 30-bar window is at most 29 bars old). It reaches 0 only when
    max_bars < period.
    source "low" (default) is the original output, unchanged.
    Warm-up: period rows, bar t included.
    NaN: a NaN in the X values of the last period rows gives NaN. A missing column raises.
    Building the component raises for a period or max_bars that is not an integer >= 1, or a source other than
    "low" or "close".

    WHY THIS CANNOT LEAK: it reads only the `low` (or `close`) column of the last `period` rows of data, the last
    one being bar t; each bar's low and close are known at that bar's close.
    """

    def __init__(self, name="Bars since low", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_ge1(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"BarsSinceLowComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"BarsSinceLowComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"BarsSinceLowComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.period = _int_ge1("period", 30)
        self.max_bars = _int_ge1("max_bars", 30)
        self.source = self.parameters.get("source", "low")
        if self.source not in ("low", "close"):
            raise ValueError(f"BarsSinceLowComponent: source must be 'low' or 'close', got {self.source!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        x = data[self.source].astype(float).iloc[-self.period:].to_numpy()
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'source': self.source, 'bars_since_low': None}
            return
        m = x.min()
        idx = int(np.flatnonzero(x == m)[-1])
        k = self.period - 1 - idx
        self._raw_value = float(max(0, self.max_bars - k))
        self.confidence = 1.0
        self.debug_info = {'source': self.source, 'bars_since_low': k, 'lowest': float(m)}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period
```

```python hand
def hand(df, params):
    period = int(params.get("period", 30))
    max_bars = int(params.get("max_bars", 30))
    source = params.get("source", "low")
    values = [float(v) for v in list(df[source])]
    t = len(values) - 1
    window = []
    for i in range(t - period + 1, t + 1):
        window.append((i, values[i]))
    for _, v in window:
        if v != v:
            return float("nan")
    best_i = None
    best_v = None
    for i, v in window:
        if best_v is None or v <= best_v:
            best_v = v
            best_i = i
    k = t - best_i
    out = max_bars - k
    if out < 0:
        out = 0
    return float(out)
```

classing: {"information": "price", "reading": "break", "source_of_return": "by sign", "direction": -1, "signal_form": "breakout", "method": "one rule", "why": "bars since the window's lowest low (or lowest close with source=close), as max_bars minus that age: largest on the bar of a fresh period low"}

checks:
BarsSinceLowComponent: every check passed
the bot's suite: = 1709 passed, 16 skipped, 75 deselected, 95636 warnings in 183.83s (0:03:03) ==
