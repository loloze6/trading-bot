# RiseTimesRangeMultipleComponent: loop20261203b_r03_run | 103-02.d1.e1.d2_wide-day-scaled-by-trend_1d | RangeTimesExcessTrendReturn

## attempt 1

answer: built
class: RiseTimesRangeMultipleComponent
settings: {"rise_period": 20, "range_period": 20, "side": "up", "exclude_current": 0, "base": "return_std", "rise_base": "excess_usual_moves", "rise_window": 365}
reason: `RiseTimesRangeMultipleComponent` with `base` "return_std" already gives the range factor, (high[t] − low[t]) / close[t] / s20. Its rise factor is the clipped percent rise, though, and the wish needs that rise counted in usual 20-day moves over 365 bars, minus one, clipped at 0. That is the same move against another base, so it is a new setting `rise_base` with its window `rise_window`, and the default "percent" keeps today's output.

table: Directional components
row: | `RiseTimesRangeMultipleComponent` | `rise_period` (5), `range_period` (20), `side` ("up"), `exclude_current` (0), `base` ("mean_range"), `rise_base` ("percent"), `rise_window` (365) | F x Q. R = close[t] / close[t-`rise_period`] − 1, and x = R ("up") or −R ("down"). `rise_base` "percent": F = max(0, x) x 100. `rise_base` "excess_usual_moves": F = max(0, x / m − 1), where m = mean over i = t-`rise_window`+1 .. t of abs(close[i] / close[i-`rise_period`] − 1), bar t included; F = 0 when m = 0. `base` "mean_range": Q = (high[t] − low[t]) / mean(high[i] − low[i]), the mean over i = t-`range_period`+1 .. t (`exclude_current` 0) or t-`range_period` .. t-1 (`exclude_current` 1); Q = 0.0 when that mean is 0. `base` "return_std": Q = (high[t] − low[t]) / close[t] / s, where s = std (ddof 1) of the `range_period` one-bar returns close[j] / close[j-1] − 1, j = t-`exclude_current`-`range_period`+1 .. t-`exclude_current`; Q = 0.0 when s = 0. At the wished settings: (high[t] − low[t]) / close[t] / s20 x max(0, (close[t] / close[t-20] − 1) / m365 − 1) | 0 and up, unbounded above, never negative; no direction. "up" is 0 when the `rise_period`-bar return is 0 or negative ("percent"), or when it is at or below one usual move ("excess_usual_moves"). "down" is the same for falls. Both are 0 for a zero-range bar t. The value grows with the move (in percent, or in usual moves beyond one) and with bar t's range against its usual size | graded | "percent": percent x range multiple ("mean_range") or x usual one-bar moves ("return_std"). "excess_usual_moves": usual `rise_period`-bar moves beyond one x the same range units | "mean_range": max(`rise_period` + 1, `range_period` + `exclude_current`) (20). "return_std": max(`rise_period` + 1, `range_period` + 1 + `exclude_current`). With "excess_usual_moves", at least `rise_window` + `rise_period` as well (385 at the wished settings) | It reads close (bars t and t-`rise_period`) and the high and low of bar t. "mean_range" adds the high and low of the base rows. "return_std" adds closes t-`exclude_current`-`range_period` .. t-`exclude_current`. "excess_usual_moves" adds closes t-`rise_window`-`rise_period`+1 .. t. A NaN in any value read gives NaN, whatever the sign of the move. A close not above 0 among the bases gives NaN (never on real bars). A mean range of 0, s = 0, or m = 0 gives 0.0 (never on real bars). These settings raise when the component is built: `rise_period` < 1, `range_period` < 2, `side` other than "up" or "down", `exclude_current` not 0 or 1, `base` other than "mean_range" or "return_std", `rise_base` other than "percent" or "excess_usual_moves", `rise_window` < 1 | Stateless. `rise_base` "percent" (default) is the original output, unchanged, with every other setting. `rise_window` is read only by "excess_usual_moves". With "excess_usual_moves", F is max(0, `MeanAbsScaledReturnComponent` (`period` = `rise_period`, `window` = `rise_window`, `form` "centred")) for "up". No config step clips inside a product, hence the setting. The value is continuous in the prices. On 1d bars the wished settings give the day's range in usual 20-day moves times the 20-day rise beyond one usual 20-day move (over 365 days). No `scaling_factor`: scale it with transforms |

```python class
class RiseTimesRangeMultipleComponent(SubStrategyComponent):
    """
    A move over rise_period bars times bar t's range against its usual size, on every bar:

        R = close[t] / close[t - rise_period] - 1
        x = R (side "up") or -R (side "down")
        rise_base = "percent" (default):        F = max(0, x) x 100
        rise_base = "excess_usual_moves":       F = max(0, x / m - 1),
            m = mean over i = t-rise_window+1 .. t of abs(close[i] / close[i-rise_period] - 1)  (bar t included);
            F = 0 when m = 0
        base = "mean_range" (default): Q = (high[t] - low[t]) / mean(high[i] - low[i]),
            i = t-range_period+1 .. t (exclude_current 0) or t-range_period .. t-1 (exclude_current 1);
            Q = 0.0 when that mean is 0
        base = "return_std": Q = (high[t] - low[t]) / close[t] / s, s = std (ddof 1) of the range_period one-bar
            returns close[j] / close[j-1] - 1, j = t-exclude_current-range_period+1 .. t-exclude_current;
            Q = 0.0 when s = 0
        raw_value = F x Q

    The wished settings are rise_period 20, range_period 20, side "up", exclude_current 0, base "return_std",
    rise_base "excess_usual_moves" and rise_window 365. They give
    (high[t] - low[t]) / close[t] / s20 x max(0, (close[t] / close[t-20] - 1) / m365 - 1).
    rise_base "percent" (the default) is the original output, unchanged, with every other setting.
    Range: 0 and up, unbounded above, never negative; no direction. It is 0 when the move is not to the counted
    side ("percent") or not beyond one usual move ("excess_usual_moves"), and 0 for a zero-range bar t.
    Warm-up: max(rise_period + 1, range_period + exclude_current) with "mean_range", or
    max(rise_period + 1, range_period + 1 + exclude_current) with "return_std". With "excess_usual_moves" it is
    also at least rise_window + rise_period.
    NaN: a NaN in any value read gives NaN, whatever the sign of the move. A close not above 0 among the closes
    used as bases (or at bar t with "return_std") also gives NaN. A mean range, s or m of 0 gives 0.0.

    WHY THIS CANNOT LEAK: it reads only the close, high and low of rows up to and including bar t (the last row of
    data), at most the last get_required_periods() rows; every value is known at bar t's close.
    """

    def __init__(self, name="RiseTimesRangeMultiple", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters
        self.rise_period = int(p.get("rise_period", 5))
        self.range_period = int(p.get("range_period", 20))
        self.side = p.get("side", "up")
        ex = p.get("exclude_current", 0)
        self.base = p.get("base", "mean_range")
        self.rise_base = p.get("rise_base", "percent")
        self.rise_window = int(p.get("rise_window", 365))
        if self.rise_period < 1:
            raise ValueError(f"RiseTimesRangeMultipleComponent: rise_period must be >= 1, got {self.rise_period}")
        if self.range_period < 2:
            raise ValueError(f"RiseTimesRangeMultipleComponent: range_period must be >= 2, got {self.range_period}")
        if self.side not in ("up", "down"):
            raise ValueError(f"RiseTimesRangeMultipleComponent: side must be 'up' or 'down', got {self.side!r}")
        if isinstance(ex, bool) or ex not in (0, 1):
            raise ValueError(f"RiseTimesRangeMultipleComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        if self.base not in ("mean_range", "return_std"):
            raise ValueError(
                f"RiseTimesRangeMultipleComponent: base must be 'mean_range' or 'return_std', got {self.base!r}")
        if self.rise_base not in ("percent", "excess_usual_moves"):
            raise ValueError(
                "RiseTimesRangeMultipleComponent: rise_base must be 'percent' or 'excess_usual_moves', "
                f"got {self.rise_base!r}")
        if self.rise_window < 1:
            raise ValueError(f"RiseTimesRangeMultipleComponent: rise_window must be >= 1, got {self.rise_window}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        high = data["high"].astype(float).to_numpy()
        low = data["low"].astype(float).to_numpy()
        t = len(close) - 1
        rp, n, ex = self.rise_period, self.range_period, self.exclude_current
        nan = float("nan")
        c_t, c_b, h_t, l_t = close[t], close[t - rp], high[t], low[t]
        self.confidence = 1.0
        if np.isnan([c_t, c_b, h_t, l_t]).any() or not c_b > 0:
            self._raw_value = nan
            return
        r = c_t / c_b - 1.0
        # range factor
        if self.base == "mean_range":
            hs = high[t - ex - n + 1: t - ex + 1]
            ls = low[t - ex - n + 1: t - ex + 1]
            if np.isnan(hs).any() or np.isnan(ls).any():
                self._raw_value = nan
                return
            b = float(np.mean(hs - ls))
            q = (h_t - l_t) / b if b != 0 else 0.0
        else:
            cs = close[t - ex - n: t - ex + 1]
            if np.isnan(cs).any() or not (cs > 0).all() or not c_t > 0:
                self._raw_value = nan
                return
            rets = cs[1:] / cs[:-1] - 1.0
            s = float(np.std(rets, ddof=1))
            q = (h_t - l_t) / c_t / s if s != 0 else 0.0
        # move factor
        x = r if self.side == "up" else -r
        if self.rise_base == "percent":
            f = max(0.0, x) * 100.0
            m = None
        else:
            cw = close[t - self.rise_window - rp + 1: t + 1]
            if np.isnan(cw).any() or not (cw > 0).all():
                self._raw_value = nan
                return
            m = float(np.mean(np.abs(cw[rp:] / cw[:-rp] - 1.0)))
            f = max(0.0, x / m - 1.0) if m != 0 else 0.0
        self._raw_value = float(f * q)
        self.debug_info = {"move": r, "move_factor": f, "range_factor": q, "usual_move": m,
                           "rise_base": self.rise_base, "base": self.base}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.base == "mean_range":
            req = max(self.rise_period + 1, self.range_period + self.exclude_current)
        else:
            req = max(self.rise_period + 1, self.range_period + 1 + self.exclude_current)
        if self.rise_base == "excess_usual_moves":
            req = max(req, self.rise_window + self.rise_period)
        return req
```

```python hand
def hand(df, params):
    import math
    rp = int(params.get("rise_period", 5))
    n = int(params.get("range_period", 20))
    side = params.get("side", "up")
    ex = int(params.get("exclude_current", 0))
    base = params.get("base", "mean_range")
    rise_base = params.get("rise_base", "percent")
    w = int(params.get("rise_window", 365))
    c = [float(x) for x in list(df["close"])]
    hi = [float(x) for x in list(df["high"])]
    lo = [float(x) for x in list(df["low"])]
    t = len(c) - 1
    nan = float("nan")

    def bad(v):
        return v != v

    if bad(c[t]) or bad(c[t - rp]) or bad(hi[t]) or bad(lo[t]):
        return nan
    if not c[t - rp] > 0:
        return nan
    move = c[t] / c[t - rp] - 1.0
    day_range = hi[t] - lo[t]

    # the bar's range against its usual size
    if base == "mean_range":
        total = 0.0
        for i in range(t - ex - n + 1, t - ex + 1):
            if bad(hi[i]) or bad(lo[i]):
                return nan
            total += hi[i] - lo[i]
        mean_range = total / n
        q = day_range / mean_range if mean_range != 0 else 0.0
    else:
        if not c[t] > 0:
            return nan
        rets = []
        for j in range(t - ex - n + 1, t - ex + 1):
            if bad(c[j]) or bad(c[j - 1]) or not c[j - 1] > 0 or not c[j] > 0:
                return nan
            rets.append(c[j] / c[j - 1] - 1.0)
        mu = sum(rets) / len(rets)
        var = 0.0
        for r in rets:
            var += (r - mu) ** 2
        s = math.sqrt(var / (len(rets) - 1))
        q = day_range / c[t] / s if s != 0 else 0.0

    # the move, in percent or in usual moves beyond one
    x = move if side == "up" else -move
    if rise_base == "percent":
        f = max(0.0, x) * 100.0
    else:
        total = 0.0
        for i in range(t - w + 1, t + 1):
            a, b = c[i], c[i - rp]
            if bad(a) or bad(b) or not a > 0 or not b > 0:
                return nan
            total += abs(a / b - 1.0)
        m = total / w
        f = max(0.0, x / m - 1.0) if m != 0 else 0.0
    return f * q
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the 20-day rise beyond one usual 20-day move (365-day mean absolute 20-day return), times the day's range in usual one-bar moves (20-day return std); side=down:-1"}

checks:
RiseTimesRangeMultipleComponent: every check passed
the bot's suite: = 1699 passed, 16 skipped, 75 deselected, 95636 warnings in 187.37s (0:03:07) ==
