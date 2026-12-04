"""Spec of CloseBelowHighExcessOverUsualComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'CloseBelowHighExcessOverUsualComponent'
SETTINGS = [{}, {"base_period": 20, "usual_period": 60}]


def hand(df, params):
    bp = int(params.get("base_period", 20))
    up = int(params.get("usual_period", 60))
    hi = [float(x) for x in list(df["high"])]
    lo = [float(x) for x in list(df["low"])]
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1

    def p_at(i):
        total = 0.0
        for j in range(i - bp + 1, i + 1):
            if hi[j] != hi[j] or lo[j] != lo[j]:
                return float("nan")
            total = total + (hi[j] - lo[j])
        mean_range = total / bp
        if cl[i] != cl[i]:
            return float("nan")
        if mean_range == 0:
            return 0.0
        return (hi[i] - cl[i]) / mean_range

    today = p_at(t)
    if today != today:
        return float("nan")
    s = 0.0
    for i in range(t - up, t):
        v = p_at(i)
        if v != v:
            return float("nan")
        s = s + v
    usual = s / up
    if not usual > 0:
        return float("nan")
    return today / usual - 1.0
