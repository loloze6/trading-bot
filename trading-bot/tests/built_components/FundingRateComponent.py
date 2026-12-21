"""Spec of FundingRateComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'FundingRateComponent'
SETTINGS = [{}, {"period": 7}, {"period": 24}, {"period": 1, "base_period": 90}, {"period": 1, "base_period": 60, "scale": "std", "exclude_current": 0}]


def hand(df, params):
    import math
    p = int(params.get("period", 1))
    bp = int(params.get("base_period", 0))
    ex = int(params.get("exclude_current", 1))
    scale = params.get("scale", "bp")
    if "funding_rate" not in df.columns:
        return float("nan")
    raw = list(df["funding_rate"])
    f = []
    for x in raw:
        try:
            v = float(x)
        except (TypeError, ValueError):
            v = float("nan")
        f.append(v)
    t = len(f) - 1
    recent = [f[t - k] for k in range(p)]
    for x in recent:
        if x != x:
            return float("nan")
    m = sum(recent) / len(recent)
    if bp == 0:
        return -m * 10000.0
    # base: bp rows ending at bar t - ex
    base = [f[t - ex - k] for k in range(bp)]
    for x in base:
        if x != x:
            return float("nan")
    b = sum(base) / len(base)
    d = m - b
    if scale == "bp":
        return -d * 10000.0
    ss = 0.0
    for x in base:
        ss = ss + (x - b) * (x - b)
    s = math.sqrt(ss / (len(base) - 1))
    if not s > 0:
        return 0.0
    return -d / s
