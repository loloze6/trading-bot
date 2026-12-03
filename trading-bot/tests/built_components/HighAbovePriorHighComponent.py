"""Spec of HighAbovePriorHighComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'HighAbovePriorHighComponent'
SETTINGS = [{}, {"period": 30}]


def hand(df, params):
    n = int(params.get("period", 30))
    highs = [float(x) for x in list(df["high"])]
    t = len(highs) - 1
    h_t = highs[t]
    if h_t != h_t:
        return float("nan")
    level = None
    for k in range(1, n + 1):
        x = highs[t - k]
        if x != x:
            return float("nan")
        if level is None or x > level:
            level = x
    if not level > 0:
        return float("nan")
    return (h_t - level) / level * 100.0
