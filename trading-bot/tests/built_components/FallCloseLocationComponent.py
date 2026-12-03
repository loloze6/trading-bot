"""Spec of FallCloseLocationComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'FallCloseLocationComponent'
SETTINGS = [{}, {"vol_period": 60}, {"vol_period": 30, "base": "mean_bar_range", "exclude_current": 1}, {"vol_period": 30, "base": "mean_bar_range", "exclude_current": 1, "side": "up"}]


def hand(df, params):
    import math
    vp = int(params.get("vol_period", 60))
    base = params.get("base", "std")
    ex = int(params.get("exclude_current", 0))
    side = params.get("side", "down")
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(c) - 1
    if side == "up":
        move = c[t] - c[t - 1]
    else:
        move = c[t - 1] - c[t]
    read = [h[t], l[t], c[t], c[t - 1]]
    if base == "std":
        # returns j = t-ex-vp+1 .. t-ex, each needs close[j-1] and close[j]
        js = [t - ex - k for k in range(vp)]
        for j in js:
            read.append(c[j])
            read.append(c[j - 1])
        for x in read:
            if x != x:
                return float("nan")
        for j in js:
            if not c[j - 1] > 0:
                return float("nan")
        if not c[t - 1] > 0:
            return float("nan")
        rets = [c[j] / c[j - 1] - 1.0 for j in js]
        mu = sum(rets) / len(rets)
        var = sum((r - mu) ** 2 for r in rets) / (len(rets) - 1)
        s = math.sqrt(var)
        f = max(0.0, move / c[t - 1]) / s if s > 0 else 0.0
    else:
        idx = [t - ex - k for k in range(vp)]
        for i in idx:
            read.append(h[i])
            read.append(l[i])
        for x in read:
            if x != x:
                return float("nan")
        b = sum(h[i] - l[i] for i in idx) / len(idx)
        f = max(0.0, move) / b if b > 0 else 0.0
    rng = h[t] - l[t]
    if rng == 0:
        loc = 0.5
    elif side == "up":
        loc = (c[t] - l[t]) / rng
    else:
        loc = (h[t] - c[t]) / rng
    return f * loc
