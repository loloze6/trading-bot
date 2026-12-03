"""Spec of CloseLocationTimesPriorDeclineComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'CloseLocationTimesPriorDeclineComponent'
SETTINGS = [{}, {"decline_period": 60}]


def hand(df, params):
    p = int(params.get("decline_period", 60))
    closes = [float(x) for x in list(df["close"])]
    highs = [float(x) for x in list(df["high"])]
    lows = [float(x) for x in list(df["low"])]
    t = len(closes) - 1
    c_now = closes[t]
    c_then = closes[t - p]
    h = highs[t]
    l = lows[t]
    for x in (c_now, c_then, h, l):
        if x != x:
            return float("nan")
    if not c_then > 0:
        return float("nan")
    if h == l:
        location = 0.5
    else:
        location = (c_now - l) / (h - l)
    ret = c_now / c_then - 1.0
    fall = -ret if ret < 0 else 0.0
    return location * fall * 100.0
