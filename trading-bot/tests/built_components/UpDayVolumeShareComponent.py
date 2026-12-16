"""Spec of UpDayVolumeShareComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'UpDayVolumeShareComponent'
SETTINGS = [{}, {"period": 20, "form": "share"}, {"period": 20, "base": "mean_volume", "base_period": 60}, {"period": 10, "form": "change", "base": "window", "base_period": 20}]


def hand(df, params):
    p = int(params.get("period", 20))
    form = params.get("form", "share")
    base = params.get("base", "window")
    bp = int(params.get("base_period", 60))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    def window(end, n):
        # up-close volume and total volume over bars end-n+1 .. end
        up = 0.0
        tot = 0.0
        for k in range(n):
            i = end - k
            if c[i] != c[i] or c[i - 1] != c[i - 1] or v[i] != v[i]:
                return None
            tot = tot + v[i]
            if c[i] > c[i - 1]:
                up = up + v[i]
        return up, tot

    cur = window(t, p)
    if cur is None:
        return float("nan")
    up, tot = cur
    if base == "mean_volume":
        s = 0.0
        for k in range(bp):
            x = v[t - k]
            if x != x:
                return float("nan")
            s = s + x
        d = s / bp
        if not d > 0:
            return float("nan")
        return up / d
    if not tot > 0:
        return float("nan")
    share = up / tot
    if form == "centred":
        return share - 0.5
    if form == "change":
        pr = window(t - p, bp)
        if pr is None:
            return float("nan")
        up_p, tot_p = pr
        if not tot_p > 0:
            return float("nan")
        return share - up_p / tot_p
    return share
