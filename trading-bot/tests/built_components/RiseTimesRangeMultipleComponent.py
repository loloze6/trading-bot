"""Spec of RiseTimesRangeMultipleComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'RiseTimesRangeMultipleComponent'
SETTINGS = [{}, {"rise_period": 5, "range_period": 20}, {"rise_period": 1, "range_period": 14, "side": "down", "exclude_current": 1}, {"rise_period": 20, "range_period": 20, "side": "up", "exclude_current": 0, "base": "return_std"}, {"rise_period": 20, "range_period": 20, "side": "up", "exclude_current": 0, "base": "return_std", "rise_base": "excess_usual_moves", "rise_window": 365}]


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
