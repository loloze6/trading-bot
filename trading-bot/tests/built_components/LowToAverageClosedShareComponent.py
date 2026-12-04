"""Spec of LowToAverageClosedShareComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LowToAverageClosedShareComponent'
SETTINGS = [{}, {"low_period": 10, "ma_period": 200}, {"low_period": 20, "ma_period": 200, "extreme": "high", "source": "close", "cap": "none"}]


def hand(df, params):
    lp = int(params.get("low_period", 10))
    mp = int(params.get("ma_period", 200))
    extreme = params.get("extreme", "low")
    source = params.get("source", "extreme")
    cap = params.get("cap", "one")
    closes = [float(x) for x in list(df["close"])]
    if source == "close":
        xs = closes
    elif extreme == "low":
        xs = [float(x) for x in list(df["low"])]
    else:
        xs = [float(x) for x in list(df["high"])]
    t = len(closes) - 1
    window = [xs[t - k] for k in range(lp)]
    cl = [closes[t - k] for k in range(mp)]
    for v in window + cl:
        if v != v:
            return float("nan")
    total = 0.0
    for v in cl:
        total = total + v
    mean = total / mp
    c = closes[t]
    if extreme == "low":
        level = window[0]
        for v in window:
            if v < level:
                level = v
        gap = mean - level
        dist = c - level
    else:
        level = window[0]
        for v in window:
            if v > level:
                level = v
        gap = level - mean
        dist = level - c
    if not gap > 0:
        return 0.0
    share = dist / gap
    if share < 0:
        share = 0.0
    if cap == "one" and share > 1:
        share = 1.0
    return share
