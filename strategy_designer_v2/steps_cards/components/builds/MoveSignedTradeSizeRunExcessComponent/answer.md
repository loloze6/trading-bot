# MoveSignedTradeSizeRunExcessComponent: n1217_tradesize_run | 133-02_sustained-large-trades-extend-move_1d | SignedLargeTradeRunStrength

## attempt 1

answer: built
class: MoveSignedTradeSizeRunExcessComponent
settings: {"period": 30, "min_run": 3, "max_bars": 60, "return_period": 3}
reason: No component measures a run of bars whose average trade size sits above its own norm. `AverageTradeSizeComponent` compares one window's trade size with a base, with no run and no sign. This new class signs that run's summed excess by the 3-bar move; it reads the coin's own bars and the coin's `trade_count` feed.

table: Directional components
row: | `MoveSignedTradeSizeRunExcessComponent` | `period` (30), `min_run` (3), `max_bars` (60), `return_period` (3) | sign(close[t] / close[t-`return_period`] − 1) x Σ (r(i) − 1) over the run i = t-n+1 .. t. size(i) = volume[i] / trade_count[i]. r(i) = size(i) / mean(size[i-`period`+1 .. i]), bar i included. n = the number of consecutive bars ending at t (bar t included) with r(i) > 1, capped at `max_bars`. The output is 0 when n < `min_run` | unbounded in practice, signed like the `return_period`-bar return; 0 when the run is shorter than `min_run` bars or the return is 0. Its size is below `max_bars` x (`period` − 1), because each r(i) is at most `period` (the mean includes bar i). It grows with each further bar in the run and with each bar's excess trade size | graded | mean trade sizes (summed excess of the ratio over 1), signed by the move | max(`max_bars` + `period` − 1, `return_period` + 1) (89) | volume and `trade_count` (a feed, any bar size) over the last `max_bars` + `period` − 1 rows; close at bars t and t-`return_period`. A NaN in any value read, a missing `trade_count` column, a trade_count not above 0, a mean size not above 0, or a close[t-`return_period`] not above 0 gives NaN (a bar without trades has no count; APT has none). These settings raise when the component is built: `period` not an integer >= 2, `min_run` not an integer >= 1, `max_bars` not an integer >= `min_run`, `return_period` not an integer >= 1 | stateless. The run is consecutive bars of above-norm average trade size, and a bar at or below its mean ends it. The value jumps from 0 to the run's sum when the run reaches `min_run` bars, drops to 0 when the run ends, and flips where the `return_period`-bar return crosses 0. Between those points it is continuous in the volumes, counts and closes. The cap binds only on a run longer than `max_bars` bars. Bar t's own size is in its mean. No `scaling_factor`: scale it with transforms |

```python class
class MoveSignedTradeSizeRunExcessComponent(SubStrategyComponent):
    """
    A run of bars trading in larger-than-usual trades, signed by the recent move:

        size(i) = volume[i] / trade_count[i]                     (the bar's average trade size)
        r(i)    = size(i) / mean(size[i-period+1 .. i])           (bar i included in its own mean)
        n       = number of consecutive bars i ending at t (bar t included) with r(i) > 1, capped at max_bars
        raw     = 0                                               when n < min_run
        raw     = sign(close[t] / close[t-return_period] - 1) x sum_{i=t-n+1..t} (r(i) - 1)   otherwise

    Range and sign: unbounded in practice, signed like the return_period-bar return. It is 0 when the run is
    shorter than min_run bars or when that return is 0. Its size is below max_bars x (period - 1), and it grows
    with each further bar in the run and with each bar's excess trade size.
    Warm-up: max(max_bars + period - 1, return_period + 1) rows, bar t included (89 at the defaults).
    NaN: a NaN volume or trade_count among the last max_bars + period - 1 rows, a missing trade_count column,
    a trade_count not above 0, a mean size not above 0, or a NaN or non-positive close at t-return_period
    (or a NaN close[t]) gives NaN.

    WHY THIS CANNOT LEAK: it reads volume and trade_count over the last max_bars + period - 1 rows, and
    close at bar t and bar t-return_period, all at or before bar t (the last row of data).
    """

    consumes_feeds = ("trade_count",)

    def __init__(self, name="Move-signed trade size run excess", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def as_int(key, default, low):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"MoveSignedTradeSizeRunExcessComponent: {key} must be an integer >= {low}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"MoveSignedTradeSizeRunExcessComponent: {key} must be an integer >= {low}, got {v!r}")
            if iv != v or iv < low:
                raise ValueError(f"MoveSignedTradeSizeRunExcessComponent: {key} must be an integer >= {low}, got {v!r}")
            return iv

        self.period = as_int("period", 30, 2)
        self.min_run = as_int("min_run", 3, 1)
        self.max_bars = as_int("max_bars", 60, self.min_run)
        self.return_period = as_int("return_period", 3, 1)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "trade_count" not in data.columns:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n_rows = self.max_bars + self.period - 1
        vol = data["volume"].astype(float).to_numpy()[-n_rows:]
        tc = data["trade_count"].astype(float).to_numpy()[-n_rows:]
        close = data["close"].astype(float).to_numpy()
        c_now = float(close[-1])
        c_ago = float(close[-1 - self.return_period])
        if (np.isnan(vol).any() or np.isnan(tc).any() or not (tc > 0).all()
                or np.isnan(c_now) or np.isnan(c_ago) or not c_ago > 0):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        size = vol / tc
        n = 0
        total = 0.0
        for k in range(self.max_bars):
            idx = n_rows - 1 - k
            m = float(size[idx - self.period + 1: idx + 1].mean())
            if not m > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            r = float(size[idx]) / m
            if r > 1.0:
                n += 1
                total += r - 1.0
            else:
                break
        if n < self.min_run:
            value = 0.0
        else:
            ret = c_now / c_ago - 1.0
            sgn = 1.0 if ret > 0 else (-1.0 if ret < 0 else 0.0)
            value = sgn * total
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"run_length": n, "excess_sum": total}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.max_bars + self.period - 1, self.return_period + 1)
```

```python hand
def hand(df, params):
    period = int(params.get("period", 30))
    min_run = int(params.get("min_run", 3))
    max_bars = int(params.get("max_bars", 60))
    rp = int(params.get("return_period", 3))
    if "trade_count" not in df.columns:
        return float("nan")
    vol = [float(x) for x in list(df["volume"])]
    cnt = [float(x) for x in list(df["trade_count"])]
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1
    first = t - (max_bars + period - 1) + 1
    for i in range(first, t + 1):
        if vol[i] != vol[i] or cnt[i] != cnt[i] or not cnt[i] > 0:
            return float("nan")
    if cl[t] != cl[t] or cl[t - rp] != cl[t - rp] or not cl[t - rp] > 0:
        return float("nan")

    def avg_size(i):
        return vol[i] / cnt[i]

    n = 0
    total = 0.0
    i = t
    while n < max_bars:
        s = 0.0
        for j in range(i - period + 1, i + 1):
            s += avg_size(j)
        mean = s / period
        if not mean > 0:
            return float("nan")
        ratio = avg_size(i) / mean
        if ratio > 1.0:
            n += 1
            total += ratio - 1.0
            i -= 1
        else:
            break
    if n < min_run:
        return 0.0
    move = cl[t] / cl[t - rp] - 1.0
    if move > 0:
        return total
    if move < 0:
        return -total
    return 0.0
```

classing: {"information": "price + volume + trades and the order book", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the summed excess of average trade size over its 30-bar mean across the current run of above-norm bars, signed by the 3-bar return"}

checks:
MoveSignedTradeSizeRunExcessComponent: every check passed
the bot's suite: = 1888 passed, 16 skipped, 76 deselected, 97582 warnings in 654.46s (0:10:54) ==
