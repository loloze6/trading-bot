# BarsSinceLowComponent: night20261210_c2b_run | 122-02.d2_burst-ending-a-long-leg_1d | LegAgeBeforeRecentFallComponent

## attempt 1

answer: built
class: BarsSinceLowComponent
settings: {"period": 60, "max_bars": 3, "source": "close", "extreme": "high", "form": "age"}
reason: No component gives the bars since the window's highest close as an age past a recent stretch. `BarsSinceLowComponent` dates the window's extreme close, but only the lowest one, and only as a countdown max(0, `max_bars` − k). No config step gives max(0, k − c): `negate` and `clip` reach only min(0, k − c), and no step adds a constant. So the class is written again with an `extreme` setting and a `form` setting, and its defaults keep today's output exactly.

table: Regime measures
row: | `BarsSinceLowComponent` | `period` (30), `max_bars` (30), `source` ("low"), `extreme` ("low"), `form` ("countdown") | k = t − j. j is the bar of the lowest X (`extreme` "low") or the highest X (`extreme` "high") among X[t-`period`+1 .. t], bar t included, the most recent such bar on a tie. X is low[i] (`source` "low"), high[i] (`source` "high") or close[i] (`source` "close"). `form` "countdown": max(0, `max_bars` − k). `form` "age": max(0, k − `max_bars`). With `period` 60, `max_bars` 3, "close", "high", "age": max(0, t − j − 3), where j is the most recent highest of the last 60 closes | "countdown": min(`max_bars`, max(0, `max_bars` − `period` + 1)) to `max_bars`, integers, never negative, no direction; `max_bars` on the bar of a fresh extreme, then one less each bar. "age": 0 to max(0, `period` − 1 − `max_bars`) (0 to 56 at the wished settings), integers, never negative, no direction; 0 at the extreme and for its first `max_bars` bars after it, then one more each bar | regime measure | bars | `period` (30; 60 at the wished settings) | low, high or close only (by `source`), over the last `period` rows. A NaN among them gives NaN. These settings raise when the component is built: `period` not an integer >= 1, `max_bars` not an integer >= 1, `source` other than "low", "high" or "close", `source` "low" with `extreme` "high", `source` "high" with `extreme` "low", `extreme` other than "low" or "high", `form` other than "countdown" or "age" | Stateless. `extreme` "low" with `form` "countdown" (the defaults) is the original output, unchanged, with every `source`. `extreme` "high" dates the window's highest value; `negate` of a low-side reading is not it. "age" counts the bars since the extreme beyond the last `max_bars`. No config step adds a constant or clips at 0 from below, hence the setting. It jumps to 0 at a new extreme, and it jumps down when the extreme leaves the window and an older-in-window extreme takes over, so it is for regime rules. On 1d bars the wished settings give how many days the leg from the 60-day closing high had run before the last 3 days. No `scaling_factor` |

```python class
class BarsSinceLowComponent(SubStrategyComponent):
    """
    Bars since the window's extreme, on every bar:

        X = low[i] (source "low", default), high[i] (source "high") or close[i] (source "close")
        window = X[t - period + 1 .. t]                                   (bar t included)
        extreme "low" (default): j = the bar of the lowest X of the window
        extreme "high":          j = the bar of the highest X of the window
        (on a tie, j is the most recent such bar)
        k = t - j                                                         (k = 0 when bar t holds the extreme)
        form "countdown" (default): raw_value = max(0, max_bars - k)
        form "age":                 raw_value = max(0, k - max_bars)

    With period 60, max_bars 3, source "close", extreme "high" and form "age", the output is max(0, t - j - 3),
    where j is the most recent highest of the last 60 closes.
    extreme "low" with form "countdown" (the defaults) gives the original output, unchanged, with every source.
    Range: "countdown" is min(max_bars, max(0, max_bars - period + 1)) to max_bars. "age" is 0 to
    max(0, period - 1 - max_bars). Both are integers, never negative, with no direction.
    Warm-up: period rows, bar t included.
    NaN: a NaN X in the window gives NaN.
    Building the component raises for a period or max_bars that is not an integer >= 1, a source other than
    "low", "high" or "close", source "low" with extreme "high", source "high" with extreme "low", an extreme
    other than "low" or "high", or a form other than "countdown" or "age".

    WHY THIS CANNOT LEAK: it reads only the column of `source` over the last period rows of data, up to and
    including bar t (the last row); each value is known at its bar's close.
    """

    def __init__(self, name="BarsSinceLow", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_at_least_one(key, default):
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

        self.period = _int_at_least_one("period", 30)
        self.max_bars = _int_at_least_one("max_bars", 30)
        self.source = self.parameters.get("source", "low")
        if self.source not in ("low", "high", "close"):
            raise ValueError(
                f"BarsSinceLowComponent: source must be 'low', 'high' or 'close', got {self.source!r}")
        self.extreme = self.parameters.get("extreme", "low")
        if self.extreme not in ("low", "high"):
            raise ValueError(f"BarsSinceLowComponent: extreme must be 'low' or 'high', got {self.extreme!r}")
        if self.source == "low" and self.extreme == "high":
            raise ValueError("BarsSinceLowComponent: source 'low' cannot be used with extreme 'high'")
        if self.source == "high" and self.extreme == "low":
            raise ValueError("BarsSinceLowComponent: source 'high' cannot be used with extreme 'low'")
        self.form = self.parameters.get("form", "countdown")
        if self.form not in ("countdown", "age"):
            raise ValueError(f"BarsSinceLowComponent: form must be 'countdown' or 'age', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        x = data[self.source].astype(float).iloc[-self.period:].to_numpy()
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'bars_since': float("nan")}
            return
        target = x.min() if self.extreme == "low" else x.max()
        idx = int(np.flatnonzero(x == target)[-1])
        k = (self.period - 1) - idx
        if self.form == "age":
            value = max(0, k - self.max_bars)
        else:
            value = max(0, self.max_bars - k)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'bars_since': k, 'extreme_value': float(target), 'extreme': self.extreme,
                           'form': self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period
```

```python hand
def hand(df, params):
    period = int(params.get("period", 30))
    max_bars = int(params.get("max_bars", 30))
    source = params.get("source", "low")
    extreme = params.get("extreme", "low")
    form = params.get("form", "countdown")
    xs = [float(v) for v in list(df[source])]
    t = len(xs) - 1
    # walk back from bar t; the first bar met holding the extreme is the most recent one
    best_val = None
    best_bar = None
    for i in range(t, t - period, -1):
        v = xs[i]
        if v != v:
            return float("nan")
        if best_val is None:
            best_val, best_bar = v, i
        elif extreme == "low" and v < best_val:
            best_val, best_bar = v, i
        elif extreme == "high" and v > best_val:
            best_val, best_bar = v, i
    k = t - best_bar
    if form == "age":
        return float(k - max_bars) if k > max_bars else 0.0
    return float(max_bars - k) if max_bars > k else 0.0
```

classing: {"information": "price", "reading": "time", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the bars since the window's most recent highest close, counted beyond the last `max_bars` bars: how long the leg from the high had run before the recent stretch"}

checks:
BarsSinceLowComponent: every check passed
the bot's suite: = 1834 passed, 16 skipped, 75 deselected, 97237 warnings in 426.01s (0:07:06) ==
