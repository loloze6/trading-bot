# ClearedPeakAgeComponent: loop20261206_r02_run | 110-02.e1_aged-ninety-day-high-clearance_1d | ClearedHighAgeComponent

## attempt 1

answer: built
class: ClearedPeakAgeComponent
settings: {"period": 90, "age": "since"}
reason: `ClearedPeakAgeComponent` with `period` 90 measures the age of the cleared prior closing high, but it counts t − 1 − j, not the wished t − j. On real daily bars this changes the output: a close that clears a high set the day before reads 0, the same as no clear, where the wish reads 1. A new setting `age` gives t − j, and its default "between" keeps today's output.

table: Regime measures
row: | `ClearedPeakAgeComponent` | `period` (60), `age` ("between") | When close[t] > H: t − 1 − j (`age` "between") or t − j (`age` "since"); otherwise 0. H = max(close[t-`period`] .. close[t-1]), bar t excluded. j is the bar of H, the most recent one on a tie. With `period` 90, "since": t − j when close[t] > max(close[t-90 .. t-1]), else 0 | "between": 0 to `period` − 1. "since": 0, or 1 to `period` (0 to 90 at the wished settings). Integers, never negative; no direction. Both are 0 on bars whose close does not clear the prior peak. "between" is also 0 when the cleared peak was set on bar t-1, while "since" reads 1 there. On a clearing bar both grow by one for each further bar the old peak stood unbroken | regime measure | bars | `period` + 1 (61; 91 at the wished settings) | Closes only (last `period` + 1 rows). A NaN close among them gives NaN, whatever the gate. These settings raise when the component is built: `period` not an integer >= 1, `age` other than "between" or "since" | Stateless. `age` "between" (default) is the original output, unchanged. "since" counts the bars from the peak's bar to bar t, so a clear of yesterday's peak reads 1 and is told apart from no clear. On clearing bars it equals "between" + 1, but no config step adds a constant on clearing bars only, hence the setting. A clear needs a strictly higher close than every prior close of the window; a tie is not one. Bar t's close cannot raise H. The value is not continuous in the closes: it jumps from 0 to the peak's age where close[t] crosses H. So it belongs in regime rules (or a config that scales it on clearing bars only), like `BarsSinceHighComponent`. A peak older than the window is not seen. On 1d bars the wished settings give, on a day that closes above the prior 90-day closing high, how many days that high had stood, counting from its own day. No `scaling_factor`: scale it with transforms |

```python class
class ClearedPeakAgeComponent(SubStrategyComponent):
    """
    The age of a prior closing peak, read on the bar whose close clears it:

        H = max(close[t-period] .. close[t-1])      (bar t excluded)
        j = the bar of H (the most recent one on a tie)
        age = "between" (default): raw_value = t - 1 - j   when close[t] > H, else 0
        age = "since":             raw_value = t - j       when close[t] > H, else 0

    With period 90 and age "since": t - j when close[t] > max(close[t-90 .. t-1]), else 0.
    Range: "between" 0 .. period - 1, "since" 0 or 1 .. period; integers, never negative, no direction.
    "between" (the default) is the original output, unchanged. "since" counts from the peak's own bar,
    so a clear of a peak set on bar t-1 reads 1 instead of 0.
    A clear needs a strictly higher close; a tie is not one. The value jumps from 0 to the age where
    close[t] crosses H, so it belongs in regime rules.
    Warm-up: period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bar t
    (the last row) included; no row after t exists in what it is given.

    NaN: a NaN close among the last period + 1 rows gives NaN, whatever the gate.
    Building the component raises for a period that is not an integer >= 1, or an age other than
    "between" or "since".
    """

    def __init__(self, name="Cleared peak age", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 60)
        if isinstance(p, bool):
            raise ValueError(f"ClearedPeakAgeComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"ClearedPeakAgeComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"ClearedPeakAgeComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self.age = self.parameters.get("age", "between")
        if self.age not in ("between", "since"):
            raise ValueError(f"ClearedPeakAgeComponent: age must be 'between' or 'since', got {self.age!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data["close"].astype(float).to_numpy()[-(self.period + 1):]
        if np.isnan(closes).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        window = closes[:-1]
        c = float(closes[-1])
        h = float(np.max(window))
        idx = int(np.flatnonzero(window == h)[-1])
        # window[0] is bar t-period, window[idx] is bar j = t-period+idx
        bars_between = (self.period - 1) - idx      # t - 1 - j
        if c > h:
            value = bars_between + (1 if self.age == "since" else 0)
        else:
            value = 0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"prior_high": h, "peak_bars_ago": bars_between + 1, "cleared": bool(c > h),
                           "age": self.age}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    period = int(params.get("period", 60))
    age = params.get("age", "between")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    for i in range(t - period, t + 1):
        if c[i] != c[i]:
            return float("nan")
    best = None
    j = None
    for i in range(t - period, t):
        if best is None or c[i] >= best:
            best = c[i]
            j = i
    if not c[t] > best:
        return 0.0
    if age == "since":
        return float(t - j)
    return float(t - 1 - j)
```

classing: {"information": "price", "reading": "break", "source_of_return": "by sign", "direction": 1, "signal_form": "breakout", "method": "several rules combined", "why": "on a close above the prior 90-day closing high, the number of bars from that high's bar to bar t; 0 otherwise"}

checks:
ClearedPeakAgeComponent: every check passed
the bot's suite: = 1722 passed, 16 skipped, 75 deselected, 95636 warnings in 175.65s (0:02:55) ==
