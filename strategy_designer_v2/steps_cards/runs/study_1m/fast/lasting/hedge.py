"""Lasting, question 5: choice and hedge together, one form (RUN.md, written before).   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore lasting/hedge.py x   -> tables/hedge.json, hedge_by_year.csv
Why this can't leak: b, sizes, choice from days to 31 December of the year before; prices and funding cut at 2026-08-31 when read."""
import sys; sys.argv = ["whole.py", "x"]
from pathlib import Path; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import prep as pr, json, numpy as np, pandas as pd; from concurrent.futures import ProcessPoolExecutor
END = pd.Timestamp("2026-08-31"); LOC = pr.w.cn.DATA; C = 5.35e-4
def held(k): b = pr.frame(k); return k, b.assign(a=b.prev_pos.abs()).groupby("day").a.mean()
def main():
    S = pr.S.set_index("key"); Z = pd.read_pickle("/root/lasting/prep.pkl"); X = Z["net"][S.index][:END]; V = X.to_numpy(); w0 = S.weight.to_numpy(float); DR = (S.half == "drawn").to_numpy(); year = X.index.year.to_numpy(); rg = np.random.default_rng(0)
    p = Path("/root/lasting/held.pkl")
    if not p.exists():
        with ProcessPoolExecutor(4) as ex: pd.DataFrame(dict(ex.map(held, S.index, chunksize=4))).to_pickle(p)
    A = pd.read_pickle(p)[S.index].reindex(X.index).to_numpy(); M = sum(pr.close(c).pct_change(fill_method=None) for c in ("BTC", "ETH")).reindex(X.index).to_numpy() / 2; m0 = np.nan_to_num(M)
    fu = pd.concat([pd.read_csv(LOC / f"krakenfutures_{c}USD_funding_1h.csv", index_col=0, parse_dates=True).funding_rate[:"2026-08-31 23:59"].resample("D").sum() for c in ("BTC", "ETH")], axis=1).mean(axis=1).reindex(X.index).fillna(0).to_numpy()
    K = {}
    for y in range(2019, 2026):
        q = year <= y; v, m = V[q], M[q]; ok = ~np.isnan(m); b = np.full(V.shape[1], np.nan); s = b.copy(); sw = b.copy()
        for j in range(V.shape[1]):
            g = ok & ~np.isnan(v[:, j])
            if g.sum() < 250 or np.std(v[g, j]) == 0: continue
            b[j] = np.cov(v[g, j], m[g])[0, 1] / np.var(m[g], ddof=1); r = v[g, j] - b[j] * m[g]; s[j] = r.mean() / r.std() * 365 ** .5; sw[j] = .01 / v[g, j].std()
        K[y] = (b, s, sw)
    def top(y, ix): s = K[y][1]; k = ix[~np.isnan(s[ix])]; o = k[np.argsort(s[k], kind="stable")]; c = (np.cumsum(w0[o]) - w0[o] / 2) / w0[o].sum(); return o[c > 2 / 3], k
    def run(ix):
        """per day: top bare, top hedged, all bare, all hedged, the top hedge's funding, money held by top hedged, money held by all hedged"""
        G = np.full((len(V), 7), np.nan); last = [0., 0.]; hs = {}
        for y in K:
            d = np.flatnonzero(year == y + 1)
            for g, k in enumerate(top(y, ix)):
                b, _, sw = K[y]; f = np.where(np.isnan(V[d][:, k]), 0, w0[k]); den = np.maximum(f.sum(1), 1e-9); x = np.nansum(V[d][:, k] * sw[k] * w0[k], 1) / den; h = -float(np.average(b[k] * sw[k], weights=w0[k])); hs.setdefault(y + 1, []).append(round(h, 2)); c = np.abs(h * m0[d]) * C; c[0] += abs(h - last[g]) * C; last[g] = h
                G[d, 2 * g] = x; G[d, 2 * g + 1] = x + h * m0[d] - c; mo = np.nansum(A[d][:, k] * sw[k] * w0[k], 1) / den + abs(h); G[d, 5 + g] = mo
                if g == 0: G[d, 4] = -h * fu[d]
        return G, hs
    N = ["top, bare", "top, HEDGED", "all, bare", "all, hedged", "funding of the top's hedge", "top hedged less top bare", "top hedged less all hedged"]; full = lambda G: np.c_[G[:, :5], G[:, 1] - G[:, 0], G[:, 1] - G[:, 3]]; per = {**{str(y): year == y for y in range(2020, 2027)}, "2022, 2025, 2026": np.isin(year, (2022, 2025, 2026)), "2020-26": year >= 2020}; mon = year * 12 + X.index.month.to_numpy(); fam = S.family.to_numpy(); out = {}; TT = []
    for nm, mask in (("every book", np.ones(len(S), bool)), ("drawn alone", DR)):
        ix = np.flatnonzero(mask); G, hs = run(ix); T = full(G); a = np.array([np.nanmean(T[d], 0) for d in per.values()]) * 36500; fs = [np.flatnonzero((fam == f) & mask) for f in np.unique(fam[mask])]; B = [[np.nanmean(q[d], 0) * 36500 for d in per.values()] for q in (full(run(np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))]))[0]) for _ in range(300))]; E = []
        for d in per.values(): g = pd.DataFrame(T[d] * 36500).groupby(mon[d]); s_, c_ = g.sum().to_numpy(), g.count().to_numpy(); j = rg.integers(0, len(s_), (1000, len(s_))); E.append((s_[j].sum(1) / c_[j].sum(1)).std(0))
        e = np.maximum(np.std(B, 0), np.array(E)); t = pd.DataFrame([[f"{v:+.1f} ({q:.1f})" for v, q in zip(x, z)] for x, z in zip(a, e)], index=list(per), columns=N); t.insert(0, "books", nm); TT.append(t); R = lambda x: round(float(np.nanmean(x) / np.nanstd(x) * 365 ** .5), 2); wf = lambda x: round(float((1 - (c := (1 + np.nan_to_num(x)).cumprod()) / np.maximum.accumulate(c)).max() * 100), 1); i = list(per).index
        out[nm] = {"hedge size, in accounts, top and all": hs, "Sharpe 2020-26": {n: R(T[per["2020-26"], j]) for j, n in enumerate(N[:4])}, "Sharpe in the hard years": {n: R(T[per["2022, 2025, 2026"], j]) for j, n in enumerate(N[:4])}, "worst fall, %": {n: wf(T[per["2020-26"], j]) for j, n in enumerate(N[:4])}, "link with the market, 2020-26": {n: round(float(np.corrcoef(np.nan_to_num(T[per["2020-26"], j]), m0[per["2020-26"]])[0, 1]), 2) for j, n in enumerate(N[:4])}, "gain a dollar held a day, bps: top hedged": {n: round(float(np.nansum(T[d, 1]) / np.nansum(G[d, 5]) * 1e4), 2) for n, d in per.items()}, "gain a dollar held a day, bps: all hedged": {n: round(float(np.nansum(T[d, 3]) / np.nansum(G[d, 6]) * 1e4), 2) for n, d in per.items()}, "money held by top hedged, accounts": round(float(np.nanmean(G[per["2020-26"], 5])), 2), "books in the top, families, daily bars": {y + 1: [len(u := top(y, ix)[0]), len(set(fam[u])), int((S.bar.to_numpy()[u] == "1d").sum())] for y in K}, "marks": {"(i) each hard year above 0": bool((a[[i("2022"), i("2025"), i("2026")], 1] > 0).all()), "(ii) together, errors": round(float(a[i("2022, 2025, 2026"), 1] / e[i("2022, 2025, 2026"), 1]), 2), "(iii) less all hedged 2020-26, errors": round(float(a[i("2020-26"), 6] / e[i("2020-26"), 6]), 2)}}
    T_ = pd.concat(TT); T_.to_csv(H / "tables/hedge_by_year.csv"); (H / "tables/hedge.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); print(T_.to_string()); print(json.dumps(out, indent=1, default=str))
if __name__ == "__main__": main()
