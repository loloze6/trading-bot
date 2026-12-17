"""Spec of FundingRateComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'FundingRateComponent'
SETTINGS = [{}, {"period": 7}, {"period": 24}, {"period": 1, "base": "prior_mean", "base_period": 90}]


def hand(df, params):
    period = int(params.get("period", 1))
    base = params.get("base", "none")
    base_period = int(params.get("base_period", 90))
    if "funding_rate" not in df.columns:
        return float("nan")
    raw = list(df["funding_rate"])
    vals = []
    for x in raw:
        if x is None:
            vals.append(float("nan"))
        else:
            try:
                vals.append(float(x))
            except (TypeError, ValueError):
                vals.append(float("nan"))
    t = len(vals) - 1
    recent = [vals[t - k] for k in range(period)]
    for x in recent:
        if x != x:
            return float("nan")
    recent_mean = sum(recent) / period
    if base == "none":
        return -recent_mean * 10000.0
    prior = [vals[t - period - k] for k in range(base_period)]
    for x in prior:
        if x != x:
            return float("nan")
    prior_mean = sum(prior) / base_period
    return (prior_mean - recent_mean) * 10000.0
