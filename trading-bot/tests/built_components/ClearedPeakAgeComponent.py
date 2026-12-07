"""Spec of ClearedPeakAgeComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'ClearedPeakAgeComponent'
SETTINGS = [{}, {"period": 60}, {"period": 90, "age": "since"}]


def hand(df, params):
    period = int(params.get("period", 60))
    age = params.get("age", "between")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    for i in range(t - period, t + 1):
        if c[i] != c[i]:
            return float("nan")
    best = None
    j = None
    for i in range(t - period, t):
        if best is None or c[i] >= best:
            best = c[i]
            j = i
    if not c[t] > best:
        return 0.0
    if age == "since":
        return float(t - j)
    return float(t - 1 - j)
