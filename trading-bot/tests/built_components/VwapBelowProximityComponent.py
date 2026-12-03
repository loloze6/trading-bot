"""Spec of VwapBelowProximityComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'VwapBelowProximityComponent'
SETTINGS = [{}, {"period": 200}]


def hand(df, params):
    n = int(params.get("period", 200))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    num = 0.0
    den = 0.0
    for k in range(n):
        ci = c[t - k]
        vi = v[t - k]
        if ci != ci or vi != vi:
            return float("nan")
        num = num + ci * vi
        den = den + vi
    if not den > 0:
        return float("nan")
    vwap = num / den
    if not vwap > 0:
        return float("nan")
    close_t = c[t]
    if close_t >= vwap:
        return 0.0
    dist = (vwap - close_t) / vwap * 100.0
    return 1.0 / (1.0 + dist)
