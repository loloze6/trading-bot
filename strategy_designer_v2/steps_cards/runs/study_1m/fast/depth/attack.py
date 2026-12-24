"""Direction 29, depth: the attack on what measure.py found, written after its table and before this one's result.   VENV_PYTHON attack.py -> attack.json
FOUND (measure.md): "level 1 %": the more buyers' money within 1 % of the price, against the last 30 days' habit, the LOWER the next move: for the market (4 to 5 errors from 0 at 1 h to 24 h, 3 at 120 h, both years), weakly between coins
  (24 and 120 h; 2024 alone within its error). The other way round from the usual tale. Where it can be false:
1 A DISGUISED TREND: when prices have risen for weeks, sellers' money may pile up above. measure.py took out the moves of 1 h to 5 days only. Here 14 and 28 days too, and the size of the swing (last 5 days' over 30 days').
2 LUCK OF A SLOW SIGNAL: it lasts for days, the errors by blocks may be too small. The signal is slid along the two years by a random gap (60 days at least, wrapped), 1,000 times, the controls taken out each time: how often as strong a link?
3 ONE EPISODE: the link by quarter (8), by kind of month, and without the 20 days that carry it most.
4 THE DEFINITION: the habit over 15 and 60 days in place of 30; the last row of the hour in place of its average.
MARK, fixed: it stands, and rules may be written on it, if after 1 the link at 24 h keeps its sign in both years and is met by luck (2) in under 1 of 100, at least 6 of 8 quarters have its sign, and falling months too.
IN MONEY, shown: the next 24 h and 120 h of the average coin after the fifth of hours with the most and the least of the signal (after 1), bps; how long the signal lasts (its link with itself a day and 5 days later).
Why this can't leak: as measure.py; 2023 and 2024 only."""
import json, numpy as np, pandas as pd, measure as m
at, after, I = m.load(); vol = m.swing(at); LP = np.log(at); av = lambda x: x.mean(axis=1).where(x.notna().sum(axis=1) >= 8).to_frame("m"); sc = lambda s: (s / s.rolling(720, min_periods=360).std()).clip(-3, 3); big = (336, 672); mt = lambda h: LP.sub(LP.shift(h)) / (vol * h ** .5)
calm = LP.diff().rolling(120, min_periods=60).std() / vol; C5 = [mt(h) for h in m.HZ]; C8 = C5 + [mt(h) for h in big] + [calm - 1]; hab = lambda i, d=30: i - i.rolling(24 * d, min_periods=12 * d).mean(); K = m.kinds().reindex(at.index.to_period("M").to_timestamp()).to_numpy(); O = {}
def last(k):
    o = {}
    for c in m.COINS: b = pd.read_pickle(m.D / f"book_{c}.pkl"); x = b["last"]; o[c] = ((x[-k] - x[k]) / (x[-k] + x[k])).where(b["n"].squeeze() >= 30)
    return pd.DataFrame(o).reindex(at.index)
S = {"level 1 %": hab(I[1]), "habit 15 days": hab(I[1], 15), "habit 60 days": hab(I[1], 60), "last row": hab(last(1)), "level 5 %": hab(I[5])}; kinds = {"falling": K < -.05, "flat": np.abs(K) <= .05, "rising": K > .05}
for view in ("market", "between coins"):
    t = av if view == "market" else m.out_market
    for n, s in S.items():
        if view == "between coins" and n != "level 1 %": continue
        a = t(sc(s)); c = [t(x) for x in C8]; L = m.left(a, c); q = {}
        for h in (1, 4, 24, 120):
            f = t(m.ahead(after, vol, h)); q[f"{h} h"] = {"moves to 5 days out": m.link(m.left(a, c[:4]), f, h), "14 and 28 days, calm out": m.link(L, f, h), "2023": m.link(L[:"2023"], f[:"2023"], h), "2024": m.link(L["2024":], f["2024":], h)}
            if n == "level 1 %": q[f"{h} h"] |= {k: m.link(L[w], f[w], h) for k, w in kinds.items()}
        if n == "level 1 %":
            for h in (24, 120):
                f = t(m.ahead(after, vol, h)); qs = L.index.to_period("Q").astype(str); q[f"{h} h"]["by quarter"] = {k: (m.link(L[qs == k], f[qs == k], h, 50) or [None])[0] for k in sorted(set(qs)) if k >= "2023"}
                z = (L * f).sum(axis=1).groupby(L.index.normalize()).sum(); drop = L.index.normalize().isin(z.sort_values().index[:20]); q[f"{h} h"]["without its 20 best days"] = m.link(L[~drop], f[~drop], h)
                y, X = f["2023":].to_numpy(), [x["2023":].to_numpy() for x in c]; A = a["2023":].to_numpy(); r = np.random.default_rng(1); real = m.link(L["2023":], f["2023":], h, 50)[0]; g = []
                for _ in range(1000 if view == "market" else 200):
                    d = int(r.integers(1440, len(A) - 1440)); u = m.left(pd.DataFrame(np.roll(A, d, 0)), [pd.DataFrame(v) for v in X]).to_numpy(); ok = np.isfinite(u) & np.isfinite(y); g.append(np.corrcoef(u[ok], y[ok])[0, 1])
                q[f"{h} h"]["slid at random: as strong, of 100"] = round(100 * float(np.mean(np.abs(g) >= abs(real))), 1); q[f"{h} h"]["slid: usual size"] = round(float(np.std(g)), 4)
            if view == "market":
                l = L["m"]["2023":]; hi, lo = l >= l.quantile(.8), l <= l.quantile(.2); mv = {h: 1e4 * np.log(after.shift(-h) / after).mean(axis=1)["2023":] for h in (24, 120)}; q["next move of the average coin, bps: most buyers' money, all hours, least"] = {f"{h} h": [round(float(v[w].mean()), 1) for w in (hi, l.notna(), lo)] for h, v in mv.items()}
            q["link with itself, 1 day, 5 days later"] = [round(float(L.stack().corr(L.shift(-k).stack())), 2) for k in (24, 120)]
        O[f"{view}: {n}"] = q
v = O["market: level 1 %"]["24 h"]; O["STANDS (market)"] = bool(v["2023"][0] < 0 and v["2024"][0] < 0 and v["slid at random: as strong, of 100"] < 1 and sum(x is not None and x < 0 for x in v["by quarter"].values()) >= 6 and v["falling"][0] < 0)
(m.HERE / "attack.json").write_text(json.dumps(O, indent=0) + "\n")
for k, q in O.items():
    print("\n" + k, "" if isinstance(q, dict) else q)
    if isinstance(q, dict): [print("  ", a, b) for a, b in q.items()]
