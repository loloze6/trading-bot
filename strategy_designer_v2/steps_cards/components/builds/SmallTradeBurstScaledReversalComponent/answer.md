# SmallTradeBurstScaledReversalComponent: n1217_tradesize_run | 133-03_small-trade-burst-move-reverts_1d | CrowdBurstReversalComponent

## attempt 1

answer: built
class: SmallTradeBurstScaledReversalComponent
settings: {"vol_period": 30, "count_period": 30, "size_period": 30}
reason: No component of the catalogue multiplies the day's swing-scaled move by the trade-count jump and the trade-size drop. The pieces exist apart (`VolatilityScaledReturnComponent`, `TradeCountRatioComponent`, `AverageTradeSizeComponent`), but no config step multiplies components or clips inside a product. So one new class computes the product, reading close, volume and the `trade_count` feed.

table: Directional components
row: | `SmallTradeBurstScaledReversalComponent` | `vol_period` (30), `count_period` (30), `size_period` (30) | −(close[t] / close[t-1] − 1) / s x max(0, C − 1) x max(0, −Z). s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t, bar t's included. C = trade_count[t] / mean(trade_count[t-`count_period`] .. trade_count[t-1]), bar t excluded from its base. Z = (volume[t] / trade_count[t]) / (sum(volume[t-`size_period`+1 .. t]) / sum(trade_count[t-`size_period`+1 .. t])) − 1, bar t included in its base (as `AverageTradeSizeComponent` `period` 1). The move factor is 0 when s = 0 | unbounded, signed against the day's move: positive after a fall, negative after a rise. It is 0 for a flat day, when today's trade count is at or below its prior mean, or when today's average trade size is at or above its usual size. The count factor is 0 and up, unbounded. The size factor is 0 to below 1. The value grows with the move in usual moves, with the count jump and with the size drop | graded | usual one-bar moves x trade-count excess (ratio − 1) x trade-size shortfall (1 − ratio) | max(`vol_period` + 1, `count_period` + 1, `size_period`) (31) | close (last `vol_period` + 1 rows), `trade_count` (bar t and bars t-`count_period` .. t-1, and the last `size_period` rows), volume (last `size_period` rows). A NaN in any value read, or a missing `trade_count` column, gives NaN whatever the gates; that happens on a bar without trades, and APT has no count at all. A close not above 0 among those read gives NaN, and so does a count base mean, trade_count[t] or a size base not above 0 (never on real bars). s = 0 gives 0 (never on real bars). These settings raise when the component is built: `vol_period` not an integer >= 2, `count_period` not an integer >= 1, `size_period` not an integer >= 2 | stateless; `consumes_feeds` = ("trade_count",). Equals −`VolatilityScaledReturnComponent` (`period` 1, `vol_period`) x max(0, `TradeCountRatioComponent` (`period` = `count_period`)) x max(0, −`AverageTradeSizeComponent` (`period` 1, `base_period` = `size_period`)). No config step multiplies components or clips inside a product, hence the class. It is continuous in the prices, volumes and counts, and exactly 0 unless both trade gates are open. On 1d bars the defaults give the day's move against itself in usual 30-day moves, times the trade-count jump over the prior 30 days, times the drop of the day's average trade size below its 30-day size. `negate` gives the with-the-move reading. No `scaling_factor`: scale it with transforms |

```python class
class SmallTradeBurstScaledReversalComponent(SubStrategyComponent):
    """
    The day's move against itself, in usual one-bar moves, weighted by a burst of many small trades:

        r[j] = close[j] / close[j-1] - 1
        s    = std (ddof 1) of r[j], j = t-vol_period+1 .. t      (bar t's return included)
        M    = -r[t] / s                                          (0 when s = 0)
        C    = trade_count[t] / mean(trade_count[t-count_period] .. trade_count[t-1])   (bar t excluded)
        Z    = (volume[t] / trade_count[t])
               / (sum(volume[t-size_period+1 .. t]) / sum(trade_count[t-size_period+1 .. t])) - 1
        raw_value = M x max(0, C - 1) x max(0, -Z)

    Range and sign: unbounded, signed against the day's move: positive after a fall, negative after a rise.
    It is 0 on a flat day, when today's trade count is at or below its prior mean (C <= 1), or when today's
    average trade size is at or above its usual size (Z >= 0). max(0, C - 1) is 0 and up; max(0, -Z) is 0 to
    below 1. Graded: it grows with the move, the count jump and the size drop.
    Warm-up: max(vol_period + 1, count_period + 1, size_period) rows, bar t included (31 at the defaults).
    NaN: a NaN close, volume or trade_count among the rows read, or a missing trade_count column, gives NaN
    whatever the gates. A bar without trades has no count, and APT has none. A close not above 0, a count base
    mean not above 0, a trade_count[t] not above 0 or a size base not above 0 gives NaN (never on real bars).
    s = 0 gives 0.

    WHY THIS CANNOT LEAK: it reads close over the last vol_period + 1 rows. It reads trade_count over the last
    max(count_period + 1, size_period) rows, and volume over the last size_period rows. All of those rows end
    at bar t, the last row of data, and every value is known at that bar's close.
    """

    consumes_feeds = ("trade_count",)

    def __init__(self, name="SmallTradeBurstScaledReversal", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int(key, default, low):
            val = self.parameters.get(key, default)
            if isinstance(val, bool):
                raise ValueError(f"SmallTradeBurstScaledReversalComponent: {key} must be an integer >= {low}, got {val!r}")
            try:
                iv = int(val)
            except (TypeError, ValueError):
                raise ValueError(f"SmallTradeBurstScaledReversalComponent: {key} must be an integer >= {low}, got {val!r}")
            if iv != val or iv < low:
                raise ValueError(f"SmallTradeBurstScaledReversalComponent: {key} must be an integer >= {low}, got {val!r}")
            return iv

        self.vol_period = _int("vol_period", 30, 2)
        self.count_period = _int("count_period", 30, 1)
        self.size_period = _int("size_period", 30, 2)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        self.confidence = 1.0
        if "trade_count" not in data.columns:
            self._raw_value = float("nan")
            return
        nan = float("nan")
        close = data["close"].astype(float).to_numpy()
        vol = data["volume"].astype(float).to_numpy()
        tc = data["trade_count"].astype(float).to_numpy()

        cl = close[-(self.vol_period + 1):]
        if np.isnan(cl).any() or not (cl > 0).all():
            self._raw_value = nan
            return
        rets = cl[1:] / cl[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        r_t = float(rets[-1])

        cur_tc = tc[-1]
        cbase = tc[-(self.count_period + 1):-1]
        sv = vol[-self.size_period:]
        stc = tc[-self.size_period:]
        if (np.isnan(cur_tc) or np.isnan(cbase).any() or np.isnan(sv).any()
                or np.isnan(stc).any()):
            self._raw_value = nan
            return
        cmean = float(cbase.mean())
        sum_v = float(sv.sum())
        sum_tc = float(stc.sum())
        if not cmean > 0 or not cur_tc > 0 or not sum_v > 0 or not sum_tc > 0:
            self._raw_value = nan
            return
        count_ratio = float(cur_tc) / cmean
        size_excess = (float(vol[-1]) / float(cur_tc)) / (sum_v / sum_tc) - 1.0

        move = -r_t / s if s > 0 else 0.0
        count_factor = max(0.0, count_ratio - 1.0)
        size_factor = max(0.0, -size_excess)
        self._raw_value = float(move * count_factor * size_factor)
        self.debug_info = {"scaled_move": move, "count_ratio": count_ratio,
                           "size_excess": size_excess, "std": s}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.vol_period + 1, self.count_period + 1, self.size_period)
```

```python hand
def hand(df, params):
    import math
    vp = int(params.get("vol_period", 30))
    cp = int(params.get("count_period", 30))
    sp = int(params.get("size_period", 30))
    if "trade_count" not in df.columns:
        return float("nan")
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    n = [float(x) for x in list(df["trade_count"])]
    t = len(c) - 1

    # one-bar returns ending at t, vp of them
    closes = [c[t - vp + k] for k in range(vp + 1)]
    for x in closes:
        if x != x or not x > 0:
            return float("nan")
    rets = []
    for k in range(1, vp + 1):
        rets.append(closes[k] / closes[k - 1] - 1.0)
    mean_r = sum(rets) / vp
    var = 0.0
    for x in rets:
        var += (x - mean_r) ** 2
    s = math.sqrt(var / (vp - 1))

    # trade count today against its prior cp-bar mean (bar t excluded)
    cbase = [n[t - k] for k in range(1, cp + 1)]
    # average trade size today against the size over the last sp bars (bar t included)
    vs = [v[t - k] for k in range(sp)]
    ns = [n[t - k] for k in range(sp)]
    for x in [n[t]] + cbase + vs + ns:
        if x != x:
            return float("nan")
    cmean = sum(cbase) / cp
    tv = sum(vs)
    tn = sum(ns)
    if not cmean > 0 or not n[t] > 0 or not tv > 0 or not tn > 0:
        return float("nan")
    count_ratio = n[t] / cmean
    size_ratio = (v[t] / n[t]) / (tv / tn) - 1.0

    move = -(c[t] / c[t - 1] - 1.0) / s if s > 0 else 0.0
    return move * max(0.0, count_ratio - 1.0) * max(0.0, -size_ratio)
```

classing: {"information": "price + volume + trades and the order book", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the day's return against itself in usual 30-day moves, times the trade-count jump over its prior mean, times the drop of the average trade size below its 30-day size"}

checks:
SmallTradeBurstScaledReversalComponent: every check passed
the bot's suite: = 1890 passed, 16 skipped, 76 deselected, 97582 warnings in 667.52s (0:11:07) ==
