"""Spec of CloseRankInWindowComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'CloseRankInWindowComponent'
SETTINGS = [{}, {"period": 30}]


def hand(df, params):
    n = int(params.get("period", 30))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    if c[t] != c[t]:
        return float("nan")
    above = 0
    for k in range(1, n + 1):
        x = c[t - k]
        if x != x:
            return float("nan")
        if x > c[t]:
            above = above + 1
    return 1.0 - above / n
