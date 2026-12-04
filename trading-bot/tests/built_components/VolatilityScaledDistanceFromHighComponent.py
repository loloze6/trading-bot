"""Spec of VolatilityScaledDistanceFromHighComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'VolatilityScaledDistanceFromHighComponent'
SETTINGS = [{}, {"period": 20, "vol_period": 20}, {"period": 1, "vol_period": 20, "source": "high", "exclude_current": 0, "base": "close"}, {"period": 1, "vol_period": 30, "source": "high", "exclude_current": 0, "base": "close", "extreme": "low"}, {"period": 1, "source": "high", "exclude_current": 0, "base": "close", "extreme": "high", "scale": "percent"}]


def hand(df, params):
    import math
    period = int(params.get("period", 20))
    vol_period = int(params.get("vol_period", 20))
    source = params.get("source", "close")
    ex = int(params.get("exclude_current", 1))
    base = params.get("base", "level")
    extreme = params.get("extreme", "high")
    scale = params.get("scale", "usual_moves")
    close = [float(x) for x in list(df["close"])]
    t = len(close) - 1
    if source == "close":
        vals = close
    else:
        vals = [float(x) for x in list(df["high" if extreme == "high" else "low"])]
    # window bars
    if ex == 1:
        idx = list(range(t - period, t))
    else:
        idx = list(range(t - period + 1, t + 1))
    w = [vals[i] for i in idx]
    ct = close[t]
    for x in w + [ct]:
        if x != x:
            return float("nan")
    R = w[0]
    for x in w:
        if extreme == "high" and x > R:
            R = x
        if extreme == "low" and x < R:
            R = x
    D = R if base == "level" else ct
    if not R > 0 or not D > 0:
        return float("nan")
    if scale == "percent":
        return (ct - R) / D * 100.0
    rets = []
    for j in range(t - vol_period + 1, t + 1):
        a, b = close[j - 1], close[j]
        if a != a or b != b or not a > 0:
            return float("nan")
        rets.append(b / a - 1.0)
    m = sum(rets) / len(rets)
    var = 0.0
    for r in rets:
        var += (r - m) ** 2
    s = math.sqrt(var / (len(rets) - 1))
    if s == 0:
        return 0.0
    return (ct - R) / D / s
