"""Spec of FallCloseLocationComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'FallCloseLocationComponent'
SETTINGS = [{}, {"vol_period": 60}, {"vol_period": 30, "base": "mean_bar_range", "exclude_current": 1}, {"vol_period": 30, "base": "std", "exclude_current": 0, "side": "up"}, {"vol_period": 30, "base": "mean_bar_range", "exclude_current": 1, "side": "up"}]


def hand(df, params):
    import math
    vp = int(params.get("vol_period", 60))
    base = params.get("base", "std")
    ex = int(params.get("exclude_current", 0))
    side = params.get("side", "down")
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    lo = [float(x) for x in list(df["low"])]
    t = len(c) - 1

    def isnan(x):
        return x != x

    # Values of bar t and the prior close
    if isnan(c[t]) or isnan(c[t - 1]) or isnan(h[t]) or isnan(lo[t]):
        return float("nan")

    if base == "std":
        # One-bar returns ending at bars t-ex-vp+1 .. t-ex
        rets = []
        for j in range(t - ex - vp + 1, t - ex + 1):
            a = c[j - 1]
            b = c[j]
            if isnan(a) or isnan(b):
                return float("nan")
            if not a > 0:
                return float("nan")
            rets.append(b / a - 1.0)
        if not c[t - 1] > 0:
            return float("nan")
        mean_r = sum(rets) / len(rets)
        var = 0.0
        for r in rets:
            var += (r - mean_r) ** 2
        s = math.sqrt(var / (len(rets) - 1))
        day = c[t] / c[t - 1] - 1.0
        if side == "up":
            move = day if day > 0 else 0.0
        else:
            move = -day if day < 0 else 0.0
        f = move / s if s > 0 else 0.0
    else:
        # Mean bar range over bars t-ex-vp+1 .. t-ex
        total = 0.0
        for i in range(t - ex - vp + 1, t - ex + 1):
            if isnan(h[i]) or isnan(lo[i]):
                return float("nan")
            total += h[i] - lo[i]
        bmean = total / vp
        diff = c[t] - c[t - 1]
        if side == "up":
            move = diff if diff > 0 else 0.0
        else:
            move = -diff if diff < 0 else 0.0
        f = move / bmean if bmean > 0 else 0.0

    # Where bar t closed in its range, read from the counted side
    width = h[t] - lo[t]
    if width == 0:
        loc = 0.5
    elif side == "up":
        loc = (c[t] - lo[t]) / width
    else:
        loc = (h[t] - c[t]) / width
    return f * loc
