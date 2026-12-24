"""Coins against coins (RUN.md, written before).   /root/venv/bin/python -W ignore positions/pairs.py   -> positions/tables/pairs.json, positions/daily_pairs.csv.gz
Why this can't leak: the ranks of an hour use rows stamped 10 minutes before its end at the latest, usual levels of the past 30 days, the list of the 30 days before; positions earn from the next bar; nothing after 2024-12-31 is on disk."""
import json
import numpy as np, pandas as pd
import ideas as I, stands as S, universe as U
fast = I.fast; F0 = fast.cs.funding
def thirds(z, H):
    n = z.notna().sum(axis=1); p = z.rank(axis=1, method="first"); k = (n // 3).where(n >= 9, 0); w = p.le(k, axis=0) * -1.0 + p.gt(n - k, axis=0) * 1.0; w = w.where(z.notna(), 0); assert (w.sum(axis=1).abs() < 1e-9).all(); return w.rolling(H, min_periods=1).mean()
def daily(w, px, n, late=0, cost=fast.COST, keep=False):
    h, r, g, c, f, t, _ = fast.run(w, px, late, cost); n = n.reindex(h.index).replace(0, np.nan); x = g - c - f - ((h * r).abs() * cost if keep else 0); D = lambda y: y.sum(axis=1).div(n).fillna(0).resample("D").sum(); return D(x), D(g), D(t), D(f)
def study(C, m, px, mask):
    z = lambda x: ((x - x.rolling(**I.R).mean()) / x.rolling(**I.R).std()).where(mask); al, big = np.log(I.known(m["all_n"], C)), np.log(I.known(m["top_size"], C)); zp = z(np.log(C)); Z = {"crowd": -z(al), "large": z(big - al)}; n = mask.sum(axis=1)
    bot = pd.read_csv(S.HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].rename("bot"); r = C.pct_change(fill_method=None).where(mask.shift(1, fill_value=False)).mean(axis=1)["2022":].resample("D").sum().rename("market"); mo = r.resample("ME").sum(); out, K = {"months the coins fell, rose": [int((mo < 0).sum()), int((mo >= 0).sum())]}, {}
    for H in (24, 120):
        tw = daily(thirds(zp, H), px, n)[0].rename("price ranks"); out[f"price ranks {H} (to compare)"] = S.line(tw)
        for k, x in Z.items():
            w = thirds(x, H); d, g, t, f = daily(w, px, n); v = d.resample("ME").sum(); o = S.line(d) | {"before costs and funding": fast.sh(g), "an hour late": fast.sh(daily(w, px, n, 1)[0]), "double cost": fast.sh(daily(w, px, n, 0, 2 * fast.COST)[0]), "equal positions paid too": fast.sh(daily(w, px, n, keep=True)[0]), "a dollar traded, bps": round(1e4 * float(g.sum() / t.sum()), 1), "traded a day, % of the account": round(100 * float(t.mean()), 1), "funding, % a year": round(-36500 * float(f.mean()), 1)}
            o["ordinary coins only"] = S.line(daily(thirds(x.where(zp.abs() < 1), H), px, n)[0]); o["% a month: coins fell, rose"] = [round(100 * float(v[mo < 0].mean()), 2), round(100 * float(v[mo >= 0].mean()), 2)]; o["t in the months they fell"] = S.tt(v[mo < 0]); o["market, price ranks, bot taken out"] = S.own(d, [r, tw, bot]); o["link with market, bot"] = [round(float(d.corr(r)), 2), round(float(d.corr(bot)), 2)]; o["distance to 2 % a day"] = fast.distance(d); out[f"pair_{k}_{H}"] = o; K[f"pair_{k}_{H}"] = d
    return out, pd.DataFrame(K)
if __name__ == "__main__":
    x = U.load(); M = U.member(x); cols = list(M.columns[M.any()]); m = I.metrics(cols, lambda p: p); assert set(cols) == set(m["oi"]); C, px = S.binance(x, cols); mask = M.reindex(columns=cols).reindex(C.index.normalize()).set_axis(C.index).fillna(False).astype(bool) & C.notna(); out, D = {}, {}
    out["at the time"], D["at the time"] = study(C, m, px, mask); fast.cs.funding = F0; C = fast.panel("1h", late=True)["close"]["2021-06":]; m = I.metrics(C.columns); out["ours, Kraken"], D["ours"] = study(C, m, {"close": C, "bar": "1h", "from": fast.FIRST}, C.notna())
    for k in ("pair_crowd_24", "pair_crowd_120", "pair_large_24", "pair_large_120"):
        a, b = out["at the time"][k], out["ours, Kraken"][k]; why = [n for n, ok in (("t", (a["t"] or 0) >= 2.9), ("late", a["an hour late"] > 0), ("years", all(v > 0 for v in a["years"].values())), ("ours", b["sharpe"] >= .5), ("ordinary", a["ordinary coins only"]["sharpe"] > 0)) if not ok]; a["FAILS ON"] = why
    (S.HERE / "tables/pairs.json").write_text(json.dumps(out, indent=1) + "\n"); pd.concat(D, axis=1).to_csv(S.HERE / "daily_pairs.csv.gz", float_format="%.6g")
    for w, o in out.items(): print("\n##", w); [print("  ", k, json.dumps(v)) for k, v in o.items()]
