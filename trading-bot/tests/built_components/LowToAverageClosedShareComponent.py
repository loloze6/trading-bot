"""Spec of LowToAverageClosedShareComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LowToAverageClosedShareComponent'
SETTINGS = [{}, {"low_period": 10, "ma_period": 200}]


def hand(df, params):
    lp = int(params.get("low_period", 10))
    mp = int(params.get("ma_period", 200))
    closes = [float(x) for x in list(df["close"])]
    lows = [float(x) for x in list(df["low"])]
    t = len(closes) - 1
    window_c = [closes[t - k] for k in range(mp)]
    window_l = [lows[t - k] for k in range(lp)]
    for v in window_c + window_l:
        if v != v:
            return float("nan")
    total = 0.0
    for v in window_c:
        total += v
    sma = total / mp
    low = window_l[0]
    for v in window_l:
        if v < low:
            low = v
    if not sma > low:
        return 0.0
    share = (closes[t] - low) / (sma - low)
    if share < 0.0:
        share = 0.0
    if share > 1.0:
        share = 1.0
    return share
