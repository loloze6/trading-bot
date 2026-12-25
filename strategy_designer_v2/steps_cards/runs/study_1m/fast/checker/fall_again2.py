"""After fall_again.py: its variant (b) gave a link of 0.70. What is it made of? WRITTEN AFTER that figure: it explains, it proves nothing by itself.
  same environment, VENV_PYTHON -W ignore fall_again2.py    -> fall_again2.json
The gain less what is held x the average coin = trading costs + WHICH coins are held against the average one + the moves inside the day. Taken apart: before costs; costs alone; before costs on daily strategies only. Then what it is worth: the fifth of the strategies best on it in the falls to 2021, their gain in the falls since 2022, as it is and held-market out, by stretch.
Why this can't leak: finished days to 2026-08-31, described."""
from fall_again import *
def two(a):
    k, f = a; d = O.days(k) if f is None else pd.read_csv(f).rename(columns={"traded": "turn"}); d = d.assign(coin=d.coin.str.removesuffix("USD"), day=pd.to_datetime(d.day.astype(str).str[:10])); d = d[d.day >= "2018-01-01"].fillna({"turn": 0}); d["g"] = d.ret + d.turn * d.coin.map(ENG) * 1e-4; return k, d.groupby("day").g.mean()
if __name__ == "__main__":
    f = C / "fall84g.pkl"
    if not f.exists():
        M = A.remade()
        with ProcessPoolExecutor(4) as ex: pd.to_pickle(pd.DataFrame(dict(ex.map(two, [(k, M.get(k)) for k in K], chunksize=4))), f)
    G = pd.read_pickle(f); N, P = frames(); ST, _ = months(); s = pd.Series([ST.get(q.to_period("M").to_timestamp(), -1) for q in N.index], N.index); mk = pd.concat({c: pd.read_csv(O.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]).assign(day=lambda t: pd.to_datetime(t.timestamp.str[:10])).drop_duplicates("day").set_index("day").close.sort_index().asfreq("D").pct_change(fill_method=None) for c in O.COINS}, axis=1).mean(axis=1).reindex(N.index); E, L = slice("2018", "2021"), slice("2022", "2026"); ok = [k for k in N if all((N[k][q] != 0).sum() > 60 for q in (E, L)) and N[k][E].count() > 365]; fam = pd.factorize([k.split("__")[0] + k.split("__")[1].split("_")[0].split(".")[0] for k in ok])[0]; FA = [np.flatnonzero(fam == i) for i in range(fam.max() + 1)]; rk = lambda a, b: float(pd.Series(a).rank().corr(pd.Series(b).rank())); g = np.random.default_rng(0); o = {}
    sd = N[ok]; HM = P[ok].mul(mk, axis=0); X = {"net less held x market (the 0.70)": N[ok] - HM, "before costs, less held x market": G[ok] - HM, "costs alone": N[ok] - G[ok]}; D1 = np.array([k.endswith("_1d") for k in ok]); by = lambda x, q: x[q][s[q] >= 0].groupby(s[q][s[q] >= 0])
    for n, x in X.items():
        a, b = [(lambda u: (u.sum().to_numpy(), u.count().to_numpy()))(by(x[q] if False else x, q)) for q in (E, L)]; e, l = N[ok][E].std().to_numpy(), N[ok][L].std().to_numpy(); fe, fl = a[0].sum(0) / a[1].sum(0) / e, b[0].sum(0) / b[1].sum(0) / l; dr = []
        for _ in range(1000): i, j = g.integers(0, len(a[0]), len(a[0])), g.integers(0, len(b[0]), len(b[0])); c = np.concatenate([FA[v] for v in g.integers(0, len(FA), len(FA))]); dr.append(rk((a[0][i].sum(0) / np.maximum(a[1][i].sum(0), 1) / e)[c], (b[0][j].sum(0) / np.maximum(b[1][j].sum(0), 1) / l)[c]))
        o[n] = {"link, error": [round(rk(fe, fl), 2), round(float(np.std(dr)), 2)], "daily strategies only": round(rk(fe[D1], fl[D1]), 2), "level in falls since 2022, middle strategy, daily swings a day": round(float(np.median(fl)), 4), "above 0, of 100": round(100 * float((fl > 0).mean()))}
    x = X["net less held x market (the 0.70)"]; sc = (by(x, E).sum().sum() / by(x, E).count().sum() / N[ok][E].std()); q = sc.rank(pct=True); o["what goes with it to 2021: held long in falls, money traded a day (costs), as ranks"] = [round(rk(sc, P[ok][E][s[E] >= 0].mean()), 2), round(rk(sc, (G[ok] - N[ok])[E].mean() / N[ok][E].std()), 2)]
    for lab, m in (("best fifth", q > .8), ("worst fifth", q <= .2), ("all", q > 0)):
        ks = list(q.index[m]); r = {}
        for n, z in (("as it is", N[ok]), ("before costs", G[ok]), ("held x market out, net", x)): y = (z[ks][L] / N[ks][E].std()).mean(axis=1); y = y / (N[ks][L] / N[ks][E].std()).mean(axis=1).std() * 1.; w = s[L]; v = y[w >= 0].groupby(w[w >= 0]).sum(); oth = y[w < 0]; r[n] = {"falls since 2022, points a stretch at 1 % a day of swing (error); above 0": [round(float(v.mean()), 1), round(float(v.std() / len(v) ** .5), 1), f"{int((v > 0).sum())} of {len(v)}"], "other months, a month": round(float(oth.groupby(oth.index.to_period("M")).sum().mean()), 1)}
        o[f"{lab} in the falls to 2021, on held x market out ({len(ks)})"] = r
    (O.H / "fall_again2.json").write_text(json.dumps(o, indent=1) + "\n"); [print(k, json.dumps(v)) for k, v in o.items()]
