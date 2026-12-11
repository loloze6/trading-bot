# UpCloseStreakLengthComponent: night20261210_c2c_run | 123-01_lower-highs-run-weekly-fall_1d | LowerHighStreakLength

## attempt 1

answer: built
class: UpCloseStreakLengthComponent
settings: {"side": "down", "source": "high"}
reason: `UpCloseStreakLengthComponent` already measures this: the length of the current run of bars that moved to one side against the prior bar, with `side` "down", a cap at `max_bars` and 0 when bar t did not move. It reads closes only, so the wish needs a new `source` setting, "high", to run the same streak on the `high` column. The default "close" keeps today's output exactly.

table: Regime measures
row: | `UpCloseStreakLengthComponent` | `max_bars` (30), `base` ("none"), `base_window` (365), `side` ("up"), `source` ("close") | X is the close (`source` "close") or the high (`source` "high"). A bar i "moves" when X[i] > X[i-1] (`side` "up") or X[i] < X[i-1] (`side` "down"). n = the number of consecutive moving bars ending at t (bar t included), capped at `max_bars`; n is 0 when bar t did not move. A completed streak is a maximal run of moving bars lying in bars t-`base_window`+1 .. t. It counts when the bar before its first bar is in that window and did not move, and the bar after its last bar is at or before t and did not move, so the open streak ending at t is excluded. K is the number of completed streaks; their lengths are uncapped. `base` "none": n. `base` "mean_streak": n / M, M = the mean length of the completed streaks. `base` "rank": (number of completed streaks with length <= n) / K. Every base gives 0 when n = 0. With `side` "down", `source` "high": the number of consecutive lower highs ending at t, capped at 30 | "none": 0 to `max_bars`, integers, never negative; no direction. "mean_streak": 0 and up, at most `max_bars`, never negative; 1 when the current streak is as long as the usual completed streak. "rank": 0 to 1 in steps of 1/K, never negative | regime measure | "none": bars. "mean_streak": multiples of the mean completed streak length. "rank": share of completed streaks | `max_bars` + 1 (31) with "none"; max(`max_bars`, `base_window`) + 1 (366) with "mean_streak" or "rank" | The `source` column only (close, or high with "high"). A NaN among the last (warmup) rows of it gives NaN. With "mean_streak" or "rank", a window with no completed streak gives NaN while n > 0 (never on real bars). These settings raise when the component is built: `max_bars` < 1, `base` other than "none", "mean_streak" or "rank", `base_window` < 3, `side` other than "up" or "down", `source` other than "close" or "high" | Stateless. `side` "up" with `source` "close" (the defaults) is the original output, unchanged. "down" counts the run of lower closes; `negate` on "up" is not it, so no config step gives it, hence the setting. `source` "high" runs the same streak on the highs: `side` "down" gives the run of lower highs, "up" the run of higher highs. No config step changes the column read, hence the setting. An equal value (a flat bar) ends either streak. The cap binds only on a streak longer than `max_bars` bars, which real 1d bars do not show. The value drops to 0 on the first bar that does not move to the counted side. No `scaling_factor`: scale it with transforms |

```python class
class UpCloseStreakLengthComponent(SubStrategyComponent):
    """
    Length of the current run of bars that moved to one side, on every bar:

        X = close (source "close", default) or high (source "high")
        bar i moves: X[i] > X[i-1] (side "up", default) or X[i] < X[i-1] (side "down")
        n = number of consecutive moving bars ending at t (bar t included), capped at max_bars; 0 when bar t
            did not move
        completed streak: a maximal run of moving bars inside bars t-base_window+1 .. t whose preceding bar is
            in that window and did not move, and whose following bar is at or before t and did not move (so the
            open streak ending at t is excluded); K = their number, lengths uncapped
        base "none" (default): raw_value = n
        base "mean_streak":    raw_value = n / mean(completed lengths)
        base "rank":           raw_value = (number of completed lengths <= n) / K
        every base gives 0 when n = 0

    With side "down" and source "high": the number of consecutive lower highs ending at t, capped at max_bars.
    Range: "none" 0 .. max_bars integers; "mean_streak" 0 .. max_bars; "rank" 0 .. 1. Never negative, no
    direction. A regime measure (it drops to 0 on the first bar that does not move to the counted side).
    Warm-up: max_bars + 1 rows with "none"; max(max_bars, base_window) + 1 with "mean_streak" or "rank".
    NaN: a NaN in the source column among the warm-up rows gives NaN; with "mean_streak" or "rank", no
    completed streak in the window while n > 0 gives NaN.
    The defaults (side "up", source "close") are the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads only the `source` column (close or high) of the last warm-up rows of data,
    the last of which is bar t; each value is known at its bar's close.
    """

    def __init__(self, name="UpCloseStreakLength", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.max_bars = int(self.parameters.get("max_bars", 30))
        if self.max_bars < 1:
            raise ValueError(f"UpCloseStreakLengthComponent: max_bars must be >= 1, got {self.max_bars}")
        self.base = self.parameters.get("base", "none")
        if self.base not in ("none", "mean_streak", "rank"):
            raise ValueError(f"UpCloseStreakLengthComponent: base must be 'none', 'mean_streak' or 'rank', "
                             f"got {self.base!r}")
        self.base_window = int(self.parameters.get("base_window", 365))
        if self.base_window < 3:
            raise ValueError(f"UpCloseStreakLengthComponent: base_window must be >= 3, got {self.base_window}")
        self.side = self.parameters.get("side", "up")
        if self.side not in ("up", "down"):
            raise ValueError(f"UpCloseStreakLengthComponent: side must be 'up' or 'down', got {self.side!r}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"UpCloseStreakLengthComponent: source must be 'close' or 'high', "
                             f"got {self.source!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        req = self.get_required_periods()
        x = data[self.source].astype(float).to_numpy()[-req:]
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        L = len(x)
        mv = np.zeros(L, dtype=bool)
        if self.side == "up":
            mv[1:] = x[1:] > x[:-1]
        else:
            mv[1:] = x[1:] < x[:-1]
        n = 0
        k = L - 1
        while k >= 1 and mv[k] and n < self.max_bars:
            n += 1
            k -= 1
        if self.base == "none" or n == 0:
            self._raw_value = float(n)
            self.confidence = 1.0
            self.debug_info = {"n": n}
            return
        first = L - self.base_window
        lengths = []
        p = first
        while p <= L - 1:
            if mv[p]:
                a = p
                while p <= L - 1 and mv[p]:
                    p += 1
                b = p - 1
                if a - 1 >= first and not mv[a - 1] and b + 1 <= L - 1 and not mv[b + 1]:
                    lengths.append(b - a + 1)
            else:
                p += 1
        if len(lengths) == 0:
            self._raw_value = float("nan")
        elif self.base == "mean_streak":
            self._raw_value = float(n / (sum(lengths) / len(lengths)))
        else:
            self._raw_value = float(sum(1 for q in lengths if q <= n) / len(lengths))
        self.confidence = 1.0
        self.debug_info = {"n": n, "completed_streaks": len(lengths)}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "none":
            return self.max_bars + 1
        return max(self.max_bars, self.base_window) + 1
```

```python hand
def hand(df, params):
    max_bars = int(params.get("max_bars", 30))
    base = params.get("base", "none")
    W = int(params.get("base_window", 365))
    side = params.get("side", "up")
    src = params.get("source", "close")
    need = max_bars + 1 if base == "none" else max(max_bars, W) + 1
    vals = [float(v) for v in list(df[src])]
    vals = vals[len(vals) - need:]
    for v in vals:
        if v != v:
            return float("nan")
    t = len(vals) - 1

    def moved(i):
        if side == "up":
            return vals[i] > vals[i - 1]
        return vals[i] < vals[i - 1]

    # current streak: walk back from bar t
    n = 0
    i = t
    while i >= 1 and n < max_bars and moved(i):
        n = n + 1
        i = i - 1
    if base == "none" or n == 0:
        return float(n)
    # completed streaks inside bars t-W+1 .. t
    lo = t - W + 1
    lens = []
    run = 0
    start = None
    for i in range(lo, t + 1):
        if moved(i):
            if run == 0:
                start = i
            run = run + 1
        else:
            if run > 0:
                # streak start..i-1, followed by non-moving bar i (<= t)
                if start - 1 >= lo and not moved(start - 1):
                    lens.append(run)
            run = 0
    # a run still open at t is the current streak: excluded
    if len(lens) == 0:
        return float("nan")
    if base == "mean_streak":
        total = 0
        for q in lens:
            total = total + q
        return n / (total / len(lens))
    cnt = 0
    for q in lens:
        if q <= n:
            cnt = cnt + 1
    return cnt / len(lens)
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "the number of consecutive lower highs ending at bar t (side down, source high), capped at max_bars; rule side=up:+1, side=down:-1"}

checks:
UpCloseStreakLengthComponent: every check passed
the bot's suite: = 1830 passed, 16 skipped, 75 deselected, 97237 warnings in 463.98s (0:07:43) ==
