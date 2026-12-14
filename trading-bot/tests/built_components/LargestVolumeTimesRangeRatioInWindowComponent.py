"""Spec of LargestVolumeTimesRangeRatioInWindowComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LargestVolumeTimesRangeRatioInWindowComponent'
SETTINGS = [{}, {"window": 20, "base_period": 90}, {"window": 20, "base_period": 90, "bars": "down"}]


def hand(df, params):
    w = int(params.get("window", 20))
    b = int(params.get("base_period", 90))
    mode = params.get("bars", "all")
    v = [float(x) for x in list(df["volume"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    t = len(v) - 1
    for i in range(t - w - b + 1, t + 1):
        if v[i] != v[i] or h[i] != h[i] or l[i] != l[i]:
            return float("nan")
    if mode == "down":
        for i in range(t - w, t + 1):
            if c[i] != c[i]:
                return float("nan")
    best = None
    for i in range(t - w + 1, t + 1):
        sv = 0.0
        sr = 0.0
        for j in range(i - b, i):
            sv = sv + v[j]
            sr = sr + (h[j] - l[j])
        mv = sv / b
        mr = sr / b
        if not mv > 0:
            return float("nan")
        vr = v[i] / mv
        rr = (h[i] - l[i]) / mr if mr != 0 else 0.0
        if mode == "down" and not (c[i] < c[i - 1]):
            continue
        s = vr * rr
        if best is None or s > best:
            best = s
    return best if best is not None else 0.0
