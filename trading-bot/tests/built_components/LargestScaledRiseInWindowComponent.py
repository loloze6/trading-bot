"""Spec of LargestScaledRiseInWindowComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LargestScaledRiseInWindowComponent'
SETTINGS = [{}, {"period": 5, "vol_period": 20}, {"period": 10, "side": "down", "base": "percent"}]


def hand(df, params):
    import math
    period = int(params.get("period", 5))
    vol_period = int(params.get("vol_period", 20))
    side = params.get("side", "up")
    base = params.get("base", "std")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    if base == "percent":
        need = period + 1
    else:
        need = max(period, vol_period) + 1
    for k in range(need):
        if c[t - k] != c[t - k]:
            return float("nan")
    # largest one-bar move to the counted side, bars t-period+1 .. t
    best = 0.0
    for i in range(t - period + 1, t + 1):
        if not c[i - 1] > 0:
            return float("nan")
        ret = c[i] / c[i - 1] - 1.0
        move = ret if side == "up" else -ret
        if move > best:
            best = move
    if base == "percent":
        return best * 100.0
    rets = []
    for j in range(t - vol_period + 1, t + 1):
        if not c[j - 1] > 0:
            return float("nan")
        rets.append(c[j] / c[j - 1] - 1.0)
    mean = 0.0
    for x in rets:
        mean += x
    mean /= len(rets)
    ss = 0.0
    for x in rets:
        ss += (x - mean) * (x - mean)
    s = math.sqrt(ss / (len(rets) - 1))
    if not s > 0:
        return 0.0
    return best / s
