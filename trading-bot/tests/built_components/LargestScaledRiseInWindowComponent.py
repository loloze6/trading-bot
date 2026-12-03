"""Spec of LargestScaledRiseInWindowComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LargestScaledRiseInWindowComponent'
SETTINGS = [{}, {"period": 5, "vol_period": 20}]


def hand(df, params):
    import math
    p = int(params.get("period", 5))
    v = int(params.get("vol_period", 20))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(p, v) + 1
    rows = c[t - need + 1:]
    for x in rows:
        if x != x:
            return float("nan")
    for x in rows[:-1]:
        if not x > 0:
            return float("nan")
    # usual swing: std (ddof 1) of the v one-bar returns ending at bar t
    rets = []
    for j in range(t - v + 1, t + 1):
        rets.append(c[j] / c[j - 1] - 1.0)
    mean = 0.0
    for x in rets:
        mean = mean + x
    mean = mean / len(rets)
    ss = 0.0
    for x in rets:
        ss = ss + (x - mean) * (x - mean)
    s = math.sqrt(ss / (len(rets) - 1))
    # largest rise of the window t-p+1 .. t, clipped at 0
    best = 0.0
    for i in range(t - p + 1, t + 1):
        rise = c[i] / c[i - 1] - 1.0
        if rise > best:
            best = rise
    if not s > 0:
        return 0.0
    return best / s
