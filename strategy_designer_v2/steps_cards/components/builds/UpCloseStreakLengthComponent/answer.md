# UpCloseStreakLengthComponent: night20261210_c2c_run | 123-03_lower-highs-delayed-fall_1d | LowerHighStreakLengthComponent

## attempt 1

answer: built
class: UpCloseStreakLengthComponent
settings: {"max_bars": 30, "side": "down", "source": "high", "lag": 1}
reason: `UpCloseStreakLengthComponent` (`side` "down", `source` "high", `max_bars` 30) already gives the run of lower highs ending at bar t, so `lag` 0 exists. `lag` 1, the run ending at bar t-1, changes the output on real bars, and no config step delays a value. The class is rewritten with a `lag` setting whose default 0 keeps today's output exactly.

table: Regime measures
row: | `UpCloseStreakLengthComponent` | `max_bars` (30), `base` ("none"), `base_window` (365), `side` ("up"), `source` ("close"), `lag` (0) | With e = t − `lag`, X is the close (`source` "close") or the high (`source` "high"). A bar i "moves" when X[i] > X[i-1] (`side` "up") or X[i] < X[i-1] (`side` "down"). n = the number of consecutive moving bars ending at e (bar e included), capped at `max_bars`; n is 0 when bar e did not move. A completed streak is a maximal run of moving bars lying in bars e-`base_window`+1 .. e. It counts when the bar before its first bar is in that window and did not move, and the bar after its last bar is at or before e and did not move, so the open streak ending at e is excluded. K is the number of completed streaks; their lengths are uncapped. `base` "none": n. `base` "mean_streak": n / M, M = the mean length of the completed streaks. `base` "rank": (number of completed streaks with length <= n) / K. Every base gives 0 when n = 0. With `side` "down", `source` "high", `lag` 1: the number of consecutive lower highs ending at t-1, capped at 30 | "none": 0 to `max_bars`, integers, never negative; no direction. "mean_streak": 0 and up, at most `max_bars`, never negative; 1 when the current streak is as long as the usual completed streak. "rank": 0 to 1 in steps of 1/K, never negative | regime measure | "none": bars. "mean_streak": multiples of the mean completed streak length. "rank": share of completed streaks | `max_bars` + 1 + `lag` (31) with "none"; max(`max_bars`, `base_window`) + 1 + `lag` (366) with "mean_streak" or "rank"; 32 at the wished settings | The `source` column only (close, or high with "high"), over the rows ending at bar t-`lag`; bars after t-`lag` are not read. A NaN among those (warmup − `lag`) rows gives NaN. With "mean_streak" or "rank", a window with no completed streak gives NaN while n > 0 (never on real bars). These settings raise when the component is built: `max_bars` < 1, `base` other than "none", "mean_streak" or "rank", `base_window` < 3, `side` other than "up" or "down", `source` other than "close" or "high", `lag` not an integer >= 0 | Stateless. `side` "up" with `source` "close" and `lag` 0 (the defaults) is the original output, unchanged, and `lag` 0 keeps every earlier output. "down" counts the run of lower closes; `negate` on "up" is not it, so no config step gives it, hence the setting. `source` "high" runs the same streak on the highs. No config step changes the column read, hence that setting. `lag` delays the whole reading: the value at t is the `lag` 0 value at bar t-`lag`. No config step delays a value, hence the setting. An equal value (a flat bar) ends either streak. The cap binds only on a streak longer than `max_bars` bars, which real 1d bars do not show. The value drops to 0 on the first bar that does not move to the counted side. On 1d bars the wished settings give the run of lower highs that ended yesterday. No `scaling_factor`: scale it with transforms |

```python class
class UpCloseStreakLengthComponent(SubStrategyComponent):
    """
    Length of the current run of bars that moved to one side, on every bar.

        e = t - lag   (lag 0, default: bar t itself)
        X = close (source "close", default) or high (source "high")
        bar i moves when X[i] > X[i-1] (side "up", default) or X[i] < X[i-1] (side "down")
        n = number of consecutive moving bars ending at e (bar e included), capped at max_bars;
            n = 0 when bar e did not move
        completed streak: a maximal run of moving bars inside bars e-base_window+1 .. e whose
            preceding bar is in that window and did not move, and whose following bar is at or
            before e and did not move (the open streak ending at e is excluded); lengths uncapped
        base "none" (default): raw_value = n
        base "mean_streak":     raw_value = n / mean(completed streak lengths)
        base "rank":            raw_value = (number of completed streaks with length <= n) / K
        every base gives 0 when n = 0

    With side "down", source "high", max_bars 30, lag 1: the number of consecutive lower highs
    ending at t-1, capped at 30.
    Range: "none" 0 .. max_bars (integers, never negative); "mean_streak" 0 and up, at most
    max_bars; "rank" 0 to 1. No direction of its own beyond the side counted.
    Warm-up: max_bars + 1 + lag rows ("none"), max(max_bars, base_window) + 1 + lag rows
    ("mean_streak", "rank"), bar t included.
    NaN: a NaN in the source column among the rows read (the last warm-up - lag rows ending at
    bar e) gives NaN. With "mean_streak" or "rank", no completed streak while n > 0 gives NaN.
    lag 0 keeps every earlier output exactly.

    WHY THIS CANNOT LEAK: it reads only the `close` (or `high`) column of rows e-W+1 .. e,
    e = t - lag <= t, W = warm-up - lag; no row after bar t (nor after bar t-lag) is read.
    """

    def __init__(self, name="UpCloseStreakLength", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.max_bars = int(self.parameters.get("max_bars", 30))
        if self.max_bars < 1:
            raise ValueError(f"UpCloseStreakLengthComponent: max_bars must be >= 1, got {self.max_bars}")
        self.base = self.parameters.get("base", "none")
        if self.base not in ("none", "mean_streak", "rank"):
            raise ValueError(f"UpCloseStreakLengthComponent: base must be 'none', 'mean_streak' or 'rank', got {self.base!r}")
        self.base_window = int(self.parameters.get("base_window", 365))
        if self.base_window < 3:
            raise ValueError(f"UpCloseStreakLengthComponent: base_window must be >= 3, got {self.base_window}")
        self.side = self.parameters.get("side", "up")
        if self.side not in ("up", "down"):
            raise ValueError(f"UpCloseStreakLengthComponent: side must be 'up' or 'down', got {self.side!r}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"UpCloseStreakLengthComponent: source must be 'close' or 'high', got {self.source!r}")
        lag = self.parameters.get("lag", 0)
        if isinstance(lag, bool):
            lag = int(lag)
        try:
            lag_int = int(lag)
        except (TypeError, ValueError):
            raise ValueError(f"UpCloseStreakLengthComponent: lag must be an integer >= 0, got {lag!r}")
        if lag_int != lag or lag_int < 0:
            raise ValueError(f"UpCloseStreakLengthComponent: lag must be an integer >= 0, got {lag!r}")
        self.lag = lag_int
        self._raw_value = 0.0

    def _span(self) -> int:
        if self.base == "none":
            return self.max_bars + 1
        return max(self.max_bars, self.base_window) + 1

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        x = data[self.source].astype(float).to_numpy()
        w = self._span()
        end = len(x) - self.lag
        seg = x[end - w:end]
        self.confidence = 1.0
        if np.isnan(seg).any():
            self._raw_value = float("nan")
            return
        if self.side == "up":
            mv = seg[1:] > seg[:-1]
        else:
            mv = seg[1:] < seg[:-1]
        m = np.concatenate([[False], mv])
        last = len(seg) - 1
        n = 0
        k = last
        while k >= 1 and m[k] and n < self.max_bars:
            n += 1
            k -= 1
        if self.base == "none" or n == 0:
            self._raw_value = float(n)
            self.debug_info = {'n': n, 'lag': self.lag}
            return
        start = len(seg) - self.base_window
        lengths = []
        k = start
        while k <= last:
            if m[k]:
                a = k
                while k <= last and m[k]:
                    k += 1
                b = k - 1
                if a > start and b < last:
                    lengths.append(b - a + 1)
            else:
                k += 1
        if len(lengths) == 0:
            self._raw_value = float("nan")
        elif self.base == "mean_streak":
            self._raw_value = float(n / (sum(lengths) / len(lengths)))
        else:
            self._raw_value = float(sum(1 for L in lengths if L <= n) / len(lengths))
        self.debug_info = {'n': n, 'completed_streaks': len(lengths), 'lag': self.lag}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self._span() + self.lag
```

```python hand
def hand(df, params):
    max_bars = int(params.get("max_bars", 30))
    base = params.get("base", "none")
    bw = int(params.get("base_window", 365))
    side = params.get("side", "up")
    source = params.get("source", "close")
    lag = int(params.get("lag", 0))
    x = [float(v) for v in list(df[source])]
    e = len(x) - 1 - lag
    if base == "none":
        first = e - max_bars
    else:
        first = e - max(max_bars, bw)
    for i in range(first, e + 1):
        if x[i] != x[i]:
            return float("nan")

    def moves(i):
        if side == "up":
            return x[i] > x[i - 1]
        return x[i] < x[i - 1]

    # current run ending at bar e
    n = 0
    i = e
    while n < max_bars and moves(i):
        n = n + 1
        i = i - 1
    if n == 0 or base == "none":
        return float(n)

    # completed streaks inside bars e-bw+1 .. e
    lo = e - bw + 1
    lengths = []
    i = lo
    while i <= e:
        if moves(i):
            a = i
            while i <= e and moves(i):
                i = i + 1
            b = i - 1
            before_ok = (a - 1 >= lo) and not moves(a - 1)
            after_ok = (b + 1 <= e) and not moves(b + 1)
            if before_ok and after_ok:
                lengths.append(b - a + 1)
        else:
            i = i + 1
    if len(lengths) == 0:
        return float("nan")
    if base == "mean_streak":
        total = 0
        for L in lengths:
            total = total + L
        return n / (total / len(lengths))
    count = 0
    for L in lengths:
        if L <= n:
            count = count + 1
    return count / len(lengths)
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "the number of consecutive lower highs ending at bar t-lag (t-1 at the wished settings), capped at 30"}

checks:
UpCloseStreakLengthComponent: every check passed
the bot's suite: = 1830 passed, 16 skipped, 75 deselected, 97237 warnings in 472.53s (0:07:52) ==
