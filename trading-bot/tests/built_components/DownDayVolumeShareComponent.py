"""Spec of DownDayVolumeShareComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'DownDayVolumeShareComponent'
SETTINGS = [{}, {"period": 10, "form": "share"}, {"period": 5, "prior_period": 20}]


def hand(df, params):
    n = int(params.get("period", 10))
    form = params.get("form", "share")
    p = params.get("prior_period", None)
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    def share(first, last):
        down = 0.0
        total = 0.0
        for i in range(first, last + 1):
            if c[i] != c[i] or c[i - 1] != c[i - 1] or v[i] != v[i]:
                return float("nan")
            total += v[i]
            if c[i] < c[i - 1]:
                down += v[i]
        if not total > 0:
            return float("nan")
        return down / total

    recent = share(t - n + 1, t)
    if p is None:
        if form == "centred":
            return recent - 0.5
        return recent
    p = int(p)
    prior = share(t - n - p + 1, t - n)
    return recent - prior
