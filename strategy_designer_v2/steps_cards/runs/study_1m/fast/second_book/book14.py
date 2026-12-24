"""Variant 14: the six true lines in one book, orders netted, two timing rules (RUN.md, frozen before any figure).   /root/venv/bin/python -W ignore second_book/book14.py test | read      -> book14.json, book14_daily.csv.gz
Why this can't leak: RUN.md; `test` finds second_book.py's own accounts again and changes the future."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent / "size"), str(H.parent)]; import second_book as S, mix, costs
TRUE = (1, 2, 3, 4, 5, 6, 8, 11); num = lambda k: int(k.split()[0])
def setup(P, rf, fd, rt):
    A = {num(k): v for k, v in S.ideas(P, rf, fd, rt).items()}; ac = {n: S.account(W, f, P, rf)[0] for n, (W, f, _) in A.items()}; cal = P["close"].index; E = S.ends(cal); E[0] = True
    sw = pd.DataFrame({n: (.01 / mix.swing(d.net)).replace(np.inf, np.nan).reindex(cal) for n, d in ac.items()}); return A, ac, sw, cal, E
def picks(ac, cal):
    """year -> ideas whose t before costs is over 2.5 to the year before"""
    return {y: tuple(n for n, d in ac.items() if len(g := d.gross[:str(y - 1)]) >= 252 and S.tt(g) > 2.5) for y in sorted(set(cal.year))}
def pay(x, fu, gain): z = x * fu; return z if gain else np.maximum(z, 0)      # funding of signed sizes: a cost only, unless `gain`
def book(A, sw, cal, E, P, rf, chosen, cost, fund=None, timing=True, only=None, gain=False):
    """chosen: year -> ideas in. Walks day by day: night position from the close of t to the open of t+1, day position after the open."""
    ms = S.ALL; C, O = P["close"][ms], P["open"][ms]; night = (O / C.shift(1) - 1).fillna(0).to_numpy(); day = ((C - O) / C.shift(1)).fillna(0).to_numpy(); f = rf.shift(1).fillna(0).to_numpy(); b = ((C - P["low"][ms]) / (P["high"][ms] - P["low"][ms]).replace(0, np.nan)).fillna(.5).to_numpy()
    lines = [n for n in A if n not in (2, 4)]; IN = pd.DataFrame({n: [n in chosen[y] for y in cal.year] for n in lines}, cal); z = sw[lines].where(IN); k = z.notna().sum(axis=1); z = z.div(k.where(k >= 3), axis=0); z = z[pd.Series(E, cal) | (IN != IN.shift(1)).any(axis=1)].fillna(0).reindex(cal).ffill().fillna(0)
    T = {}; Wn = {n: A[n][0].reindex(columns=ms).fillna(0).mul(z[n], axis=0) for n in lines}
    if only: Wn = {n: w * np.isin(ms, only) for n, w in Wn.items()}
    for kind in ("close", "open"): T[kind] = sum([w for n, w in Wn.items() if A[n][1] == kind], pd.DataFrame(0., cal, ms)).to_numpy()
    two, ten = np.isin(ms, ["SPY", "QQQ"]), np.isin(ms, S.TEN); c = np.array([cost[m] for m in ms]) * 1e-4; fu = np.array([(fund or {}).get(m, 0.) for m in ms]) / 252; pos = np.zeros(len(ms)); waited = np.zeros(len(ms), bool); out = []; owed = np.zeros(len(ms))
    for t in range(len(cal) - 1):
        yr = chosen[cal[t].year]; h1, h6 = timing and 4 in yr, timing and 2 in yr; step = T["close"][t] - (T["close"][t - 1] if t else 0); late = two & (step < 0) & h1; send = np.where(late, 0., step); n = pos + send; paid = np.abs(send) @ c; q = np.abs(send).sum()      # the close of t: calendar lines
        want = T["close"][t] + T["open"][t]; o = want - n; hold = ten & h6 & ~waited & (((o > 1e-12) & (b[t] >= .8)) | ((o < -1e-12) & (b[t] <= .2))); waited = hold; o = np.where(hold, 0., o); d = n + o; paid += np.abs(o) @ c; q += np.abs(o).sum()      # the open of t+1
        out.append((n @ (night[t + 1] - f[t + 1]) + d @ day[t + 1] - paid - pay(d, fu, gain).sum(), n @ (night[t + 1] - f[t + 1]) + d @ day[t + 1], q, np.abs(d).sum())); pos = d
    r = pd.DataFrame(out, cal[1:], columns=["net", "gross", "traded", "size"]); live = k.ge(3); return r[live.idxmax():].iloc[1:], Wn
def alone(A, Wn, P, rf, cost, fund=None):
    """Each line of the book by itself, its own orders, its own fill."""
    out = {}
    for n, w in Wn.items():
        d, _ = S.account(w, A[n][1], P, rf, 0.); g = d.gross - sum((w[m].fillna(0).diff().abs().shift(1) * cost[m] * 1e-4 + pay(w[m].shift(1).fillna(0), (fund or {}).get(m, 0) / 252, False)).fillna(0) for m in w).reindex(d.index); out[n] = g
    return pd.DataFrame(out)
def test():
    P, rf = S.prices(); fd, rt = S.fed(), S.rates_(); A, ac, sw, cal, E = setup(P, rf, fd, rt); nine = {m: 9. for m in S.ALL}; one = sw * 0 + 1.
    for n in (1, 3, 5, 6, 8, 11):      # one line at a fixed scale must be second_book.py's own account
        z = one.copy(); z[:] = np.nan; z[n] = 3.; z[[x for x in z if x not in (n, 2, 4)][:3]] = 3.; B = {k: (v if k == n else (v[0] * 0, v[1], v[2])) for k, v in A.items()}; every = {y: tuple(x for x in A if x not in (2, 4)) for y in set(cal.year)}; r, _ = book(B, z, cal, E, P, rf, every, nine, timing=False); lines = int(z[[x for x in A if x not in (2, 4)]].notna().sum(axis=1).iloc[-1]); x = ac[n].net[r.index[0]:]; a = r.net.reindex(x.index) * lines / 3; g = float((a - x).iloc[300:].abs().max()); assert g < 1e-12, (n, g)
    print("one line alone = second_book.py's account: ok"); every = {y: TRUE for y in set(cal.year)}; r0 = book(A, sw, cal, E, P, rf, every, nine)[0]
    for cut in ("2008-10-15", "2018-02-05"):
        Q = {k: v.copy() for k, v in P.items()}; late = rf.index > cut; zz = np.exp(np.random.default_rng(1).normal(0, .05, (late.sum(), len(S.ALL))))
        for k in ("open", "high", "low", "close"): Q[k].loc[late] = Q[k].loc[late] * zz
        A2, ac2, sw2, _, _ = setup(Q, rf, fd, rt); r1 = book(A2, sw2, cal, E, Q, rf, every, nine)[0]; assert np.allclose(r0[:cut], r1[:cut]) and not np.allclose(r0, r1) and picks(ac, cal)[int(cut[:4])] == picks(ac2, cal)[int(cut[:4])]
    print("the past does not move when the future changes: ok")
def read():
    P, rf = S.prices(); assert rf.index.max() <= pd.Timestamp("2021-12-31"); A, ac, sw, cal, E = setup(P, rf, S.fed(), S.rates_()); K = json.loads((H / "costs.json").read_text()); FU = json.loads((H / "funding.json").read_text()); cs = K["cost a side, bps, fee in, 250 and 2,500 USD"]; best = {m: min(L, key=lambda s: K[s]["all"][1]) for m, L in costs.M.items()}; fund = {m: FU[s]["used"] for m, s in best.items()}
    nine = {m: 9. for m in S.ALL}; C = {"(a) 9 bps": (nine, None), "(b) 250 USD": ({m: cs[m][0] if m in cs else 9. for m in S.ALL}, fund), "(b) 2,500 USD": ({m: cs[m][1] if m in cs else 9. for m in S.ALL}, fund)}; froz = {y: TRUE for y in set(cal.year)}; twin = picks(ac, cal); r2 = lambda x, k=2: round(float(x), k); bot = pd.read_csv(H.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:"2021-12-31"]; hold = S.account(S.even(P["close"][S.TEN].notna().astype(float).where(P["close"][S.TEN].notna())), "close", P, rf, 0.)[0].gross; D, out = {}, {"contracts used": best, "funding less the bill, a year": fund, "cost a side, bps": cs, "samples": [K["samples"], K["from"], K["to"]]}
    def desc(d):
        n = d.net; x = pd.concat([n, hold], axis=1).dropna().to_numpy(); X = np.c_[np.ones(len(x)), x[:, 1]]; q = np.linalg.lstsq(X, x[:, 0], rcond=None)[0]; e = x[:, 0] - X @ q; se = (e @ e / (len(x) - 2) * np.linalg.inv(X.T @ X)[0, 0]) ** .5; full = n.reindex(pd.date_range("2018-01-01", "2021-12-31")).fillna(0); wk = pd.concat({"b": bot, "o": full}, axis=1)["2018-09":].resample("7D").sum(); m = {"bot": .18, "new": float(d["size"].max())}; two, one = (mix.mix(z, 2, .013, m, None)[0]["2018-11":] for z in ({"bot": bot, "new": full}, {"bot": bot})); s3 = lambda z: r2(z.mean() / z.std() * 365 ** .5)
        return {"from": str(d.index[0].date()), "sharpe": r2(S.sh(n)), "error": r2((252 / len(n)) ** .5), "t": r2(S.tt(n)), "before costs": r2(S.sh(d.gross)), "by stretch": {f"{a}-{str(z)[2:]}": r2(S.sh(n[str(a):str(z)])) for a, z in ((1993, 2001), (2002, 2007), (2008, 2012), (2013, 2017), (2018, 2021))}, "t left once holding stocks is out": r2(q[0] / se), "bps gained a dollar traded": r2(1e4 * n.sum() / d.traded.sum(), 1), "link with the bot 2018-21": r2(wk.b.corr(wk.o)), "beside the bot 2018-11 to 2021, no cap: bot, with it": [s3(one), s3(two)]}
    for c, (k, fu) in C.items():
        for nm, ch in (("frozen", froz), ("twin", twin)): d, Wn = book(A, sw, cal, E, P, rf, ch, k, fu); D[f"{nm}, {c}"] = d.net; out[f"{nm}, {c}"] = desc(d)
        d, Wn = book(A, sw, cal, E, P, rf, froz, k, fu); L = alone(A, Wn, P, rf, k, fu)[[1, 3, 5, 6, 8, 11]].loc[d.index]; R = L.corr().to_numpy()[np.triu_indices(6, 1)]; s, rho = float(np.mean([S.sh(L[n]) for n in L])), float(R.mean()); need = .86 ** 2 * (1 - rho) / (s * s - .86 ** 2 * rho)
        out[f"frozen, {c}"] |= {"funding also as a gain": r2(S.sh(book(A, sw, cal, E, P, rf, froz, k, fu, gain=True)[0].net)), "no funding": r2(S.sh(book(A, sw, cal, E, P, rf, froz, k)[0].net)), "no timing rules": r2(S.sh(book(A, sw, cal, E, P, rf, froz, k, fu, timing=False)[0].net)), "no netting, no timing": r2(S.sh(L.sum(axis=1))), "listed markets only": r2(S.sh(book(A, sw, cal, E, P, rf, froz, k, fu, only=S.LISTED)[0].net)), "each line": {n: r2(S.sh(L[n])) for n in L}, "links between lines": {f"{a}-{b}": r2(L[a].corr(L[b])) for i, a in enumerate(L) for b in list(L)[i + 1:]}, "mean sharpe, mean link": [r2(s), r2(rho)], "ideas needed for 0.86": r2(need, 1) if need > 0 else "none is enough", "the most any number gives": r2(s / rho ** .5) if rho > 0 else None, "same, if unlinked (link 0)": r2((.86 / s) ** 2, 1)}
    out["the twin's ideas by year"] = {int(y): list(v) for y, v in twin.items()}; m = out["frozen, (b) 2,500 USD"]["sharpe"]; out["MARK 0.86 to 2021 under (b), 2,500 USD"] = bool(m >= .86); (H / "book14.json").write_text(json.dumps(out, indent=1) + "\n"); pd.DataFrame(D).to_csv(H / "book14_daily.csv.gz", float_format="%.6g"); [print(k, "|", json.dumps(v)) for k, v in out.items()]
if __name__ == "__main__": {"test": test, "read": read}[sys.argv[1]]()
