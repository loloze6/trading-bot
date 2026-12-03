"""Spec of PullbackToAdvanceVolumeFadeComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'PullbackToAdvanceVolumeFadeComponent'
SETTINGS = [{}, {"period": 10, "advance_period": 10}, {"period": 10, "source": "close", "statistic": "log_slope"}]


def hand(df, params):
    import math
    p = int(params.get("period", 10))
    a = int(params.get("advance_period", 10))
    src = params.get("source", "high")
    stat = params.get("statistic", "log_ratio")
    xs = [float(v) for v in list(df[src])]
    vol = [float(v) for v in list(df["volume"])]
    t = len(xs) - 1
    window = [xs[i] for i in range(t - p + 1, t + 1)]
    for v in window:
        if v != v:
            return float("nan")
    best = window[0]
    for v in window:
        if v > best:
            best = v
    h = t - p + 1
    for i in range(t - p + 1, t + 1):
        if xs[i] == best:
            h = i  # keep the most recent on a tie
    if stat == "log_ratio":
        if h == t:
            return 0.0
        adv = [vol[i] for i in range(h - a + 1, h + 1)]
        pull = [vol[i] for i in range(h + 1, t + 1)]
        for v in adv + pull:
            if v != v:
                return float("nan")
        ma = sum(adv) / len(adv)
        mp = sum(pull) / len(pull)
        if not (ma > 0 and mp > 0):
            return float("nan")
        return math.log(ma / mp)
    # log_slope
    if t - h < 2:
        return 0.0
    seg = [vol[i] for i in range(h, t + 1)]
    for v in seg:
        if v != v or not v > 0:
            return float("nan")
    ys = [math.log(v) for v in seg]
    m = len(ys)
    xbar = (m - 1) / 2.0
    ybar = sum(ys) / m
    num = 0.0
    den = 0.0
    for k in range(m):
        num += (k - xbar) * (ys[k] - ybar)
        den += (k - xbar) * (k - xbar)
    return -(num / den)
