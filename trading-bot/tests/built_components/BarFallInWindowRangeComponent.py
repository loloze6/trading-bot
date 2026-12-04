"""Spec of BarFallInWindowRangeComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BarFallInWindowRangeComponent'
SETTINGS = [{}, {"period": 20}]


def hand(df, params):
    p = int(params.get("period", 20))
    highs = [float(x) for x in list(df["high"])]
    lows = [float(x) for x in list(df["low"])]
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    window_h = []
    window_l = []
    for i in range(t - p + 1, t + 1):
        window_h.append(highs[i])
        window_l.append(lows[i])
    values = window_h + window_l + [closes[t], closes[t - 1]]
    for x in values:
        if x != x:
            return float("nan")
    top = window_h[0]
    for x in window_h:
        if x > top:
            top = x
    bottom = window_l[0]
    for x in window_l:
        if x < bottom:
            bottom = x
    width = top - bottom
    drop = closes[t - 1] - closes[t]
    if drop < 0:
        drop = 0.0
    if width == 0:
        return 0.0
    return drop / width
