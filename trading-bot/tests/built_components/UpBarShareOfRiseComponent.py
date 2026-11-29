"""Spec of UpBarShareOfRiseComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'UpBarShareOfRiseComponent'
SETTINGS = [{}, {"period": 6}]


def hand(df, params):
    n = int(params.get("period", 6))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    window = c[t - n: t + 1]
    for x in window:
        if x != x:
            return float("nan")
    if not c[t] > c[t - n]:
        return 0.0
    count = 0
    for i in range(t - n + 1, t + 1):
        if c[i] > c[i - 1]:
            count = count + 1
    return count / n
