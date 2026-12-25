"""Part 2 of RUN.md: the bot and its opposite together.   VENV_PYTHON -W ignore opposites/pair.py test | run   -> opposites/tables/pair.json, pair_days.csv.gz, months.csv
Why this can't leak: lists from the 90 days before a month, sizes from the swing of the days before (shifted by one), corrections at the close they read; nothing after 2026-08-31 (asserted)."""
import json, sys; import numpy as np, pandas as pd, one_coin as o
h = o.h; D1 = o.D1; Z = pd.Timestamp("2026-08-31")
def daily(C, V, F, lo, hi, a, z, least=8, fill=None, allowed=None):
    """BTC held 1, the list sold 1 in equal parts, both brought back at each close. Net and parts, shares of the account. `fill`: other prices the corrections are filled at (the list still reads C)."""
    C = C[[p for p in C if h.base(p) not in o.NOT]]; V = V[C.columns]; born = C.apply(pd.Series.first_valid_index); full = C.ffill(); B = "BTCUSDT"; out = []; old = {}
    for s in pd.date_range(a, z, freq="MS"):
        d = s - D1; e = min(s + pd.offsets.MonthEnd(0), pd.Timestamp(z)); q = V[d - 89 * D1:d].sum(); ok = [p for p in C if pd.notna(born[p]) and born[p] <= d - 89 * D1 and pd.notna(C.at[d, p])]; rank = q[ok].sort_values(ascending=False, kind="stable").index; L = [(k, p) for k, p in enumerate(rank) if lo <= k < hi and p != B and (allowed is None or allowed(p, s))]
        if len(L) < least or B not in rank: old = {}; continue
        ps = [B] + [p for _, p in L]; w = np.r_[1., -np.ones(len(L)) / len(L)]; R = np.array([o.rate(B, 0, s)] + [o.rate(p, k, s) for k, p in L]); X = (full if fill is None else fill).loc[d:e, ps].to_numpy(float); r = X[1:] / X[:-1] - 1; T = full.loc[s:e].index
        f = np.nan_to_num(F.reindex(index=T, columns=ps).to_numpy(float)) if F is not None else np.r_[.000237, np.zeros(len(L))] * np.ones((len(T), 1)); new = dict(zip(ps, w)); rt = dict(zip(ps, R)); first = sum(abs(new.get(p, 0) - old.get(p, 0)) * rt.get(p, 25e-4) for p in set(new) | set(old)); ft = sum(abs(new.get(p, 0) - old.get(p, 0)) for p in set(new) | set(old))
        for i, t in enumerate(T):
            mv, fu = w * r[i], -w * f[i]; g = mv.sum() + fu.sum(); after = w * (1 + r[i]) / (1 + g); last = i == len(T) - 1; tr = 0 * w if last else np.abs(after - w); out.append((t, mv.sum(), fu.sum(), float(tr @ R) + (first if i == 0 else 0), float(tr.sum()) + (ft if i == 0 else 0), len(L), r[i][0], r[i][1:].mean(), float(np.abs(w) @ R)))
            if last: old = dict(zip(ps, after))
    d = pd.DataFrame(out, columns=["day", "moves", "funding", "cost", "traded", "coins", "btc", "average coin", "enter"]).set_index("day"); d["net"] = d.moves + d.funding - d.cost; assert d.index.max() <= Z; return d
def sized(x): return x / (x.rolling(90, min_periods=60).std().shift(1) * 365 ** .5) * .1        # 10 % a year of swing asked, from the days before
sh = lambda x: float(x.mean() / x.std() * 365 ** .5)
def fall10(x): return round(100 * h.fall(x * (.1 / 365 ** .5 / x.std())), 1)                    # worst fall with the whole stretch brought to 10 % a year of swing
def both(b, x, share):
    u = pd.concat({"bot": sized(b), "opp": sized(x)}, axis=1).dropna(); u["pair"] = (1 - share) * u.bot + share * u.opp; return u
def read(u):
    out = {}; r = np.random.default_rng(0)
    for n, a, z in [("all", "2018", "2026"), ("2018-21", "2018", "2021"), ("2022-26", "2022", "2026")] + [(str(y), str(y), str(y)) for y in range(2018, 2027)]:
        v = u[a:z]
        if len(v) < 60: continue
        m = len(v) // 30; w = v[["bot", "opp", "pair"]].to_numpy()[:m * 30].reshape(m, 30, 3); q = w[r.integers(0, m, (2000, m))].reshape(2000, -1, 3); s = q.mean(1) / q.std(1) * 365 ** .5; out[n] = {"bot": f"{sh(v.bot):.2f} ({s[:, 0].std():.2f})", "opposite": f"{sh(v.opp):.2f} ({s[:, 1].std():.2f})", "pair": f"{sh(v.pair):.2f} ({s[:, 2].std():.2f})", "pair less bot": f"{sh(v.pair) - sh(v.bot):+.2f} ({(s[:, 2] - s[:, 0]).std():.2f})", "worst fall at 10 % swing: bot, pair": [fall10(v.bot), fall10(v.pair)], "link": round(float(v.resample('7D').sum()[["bot", "opp"]].corr().iloc[0, 1]), 2)}
    return out
def test():
    ix = pd.date_range("2020-01-01", "2020-07-31"); C = pd.DataFrame(100., ix, ["BTCUSDT", "AUSDT", "BUSDT"]); V = C * 0 + 1; C.loc["2020-06-10":, "AUSDT"] = 200; C.loc["2020-06-11":, "AUSDT"] = 100; d = daily(C, V, C * 0, 0, 60, "2020-06-01", "2020-06-30", 2); assert abs(d.moves["2020-06-10"] + .5) < 1e-12 and abs(d.moves["2020-06-11"] - .25) < 1e-12; assert abs(d.traded.iloc[0] - 2) < 1e-12 and abs(d.traded["2020-06-10"] - (abs(1 / .5 - 1) + abs(-1 / .5 + .5) + abs(-.5 / .5 + .5))) < 1e-12; G = C * 0; G["AUSDT"] = .001; assert abs(daily(C, V, G, 0, 60, "2020-06-01", "2020-06-30", 2).funding.sum() - 30 * .5 * .001) < 1e-9; x = pd.Series(np.r_[np.ones(99), 50.] * np.tile([1, -1], 50), ix[:100]); assert 49 < abs(sized(x).iloc[-1] / sized(x).iloc[-2]) < 51; print("tests: a double and its way back, the trades of a correction, funding received, size from the days before: ok")
if __name__ == "__main__":
    test()
    if sys.argv[1] == "run":
        PC, PV, SC, SV, F = h.tables(); B = pd.read_csv("/root/opposites/bot_days.csv.gz", parse_dates=["day"]); assert B.day.max() <= Z; bots = {k: g.set_index("day") for k, g in B.groupby("book")}; bot = {k: g.gain_our_cost.reindex(pd.date_range(g.index[0], Z)).fillna(0) for k, g in bots.items()}; out, keep = {}, {}
        old = daily(SC, SV, None, 0, 60, "2018-01-01", "2021-12-31"); X = {}
        for n, (lo, hi) in {"60 most traded, each day": (0, 60), "places 1 to 200, each day": (0, 200), "places 101 to 160, each day": (100, 160)}.items(): X[n] = daily(PC, PV, F, lo, hi, "2022-01-01", "2026-08-31")
        main = pd.concat([old, X["60 most traded, each day"]]); m0, _ = h.book(SC, SV, None, "2018-01-01", "2021-12-31", least=8); m1, _ = h.book(PC, PV, F, "2022-01-01", "2026-08-31")
        S = {"60 most traded, each day": main.net, "60 most traded, by the month": pd.concat([m0.net, m1.net]), **{k: v.net for k, v in X.items() if "60 most" not in k}}
        for k, x in S.items():
            for b in ("replay", "v8"):
                for q in (.25, .5):
                    if b == "v8" and (q == .5 or k != "60 most traded, each day"): continue
                    u = both(bot[b], x[x.index >= bot[b].index[0]], q); out[f"{k}; {b}; {q:g} of the risk"] = read(u); keep[f"{k}; {b}; {q:g}"] = u
        p = keep["60 most traded, each day; replay; 0.25"]; out["points a year of the opposite as it is, each day: moves, funding, cost"] = {n: [round(36500 * float(v), 1) for v in main.loc[a:z, ["moves", "funding", "cost"]].mean()] for n, a, z in [("2018-21", "2018", "2021"), ("2022-26", "2022", "2026")] + [(str(y), str(y), str(y)) for y in range(2018, 2027)]}
        mo = (100 * p.resample("MS").sum()).round(1); mo["average coin less bitcoin"] = (100 * (main["average coin"] - main.btc).resample("MS").sum()).round(0); mo.index = mo.index.astype(str).str[:7]; mo.to_csv(o.H / "tables/months.csv"); w = (100 * p.nsmallest(20, "pair")).round(2).join((100 * main[["btc", "average coin"]]).round(1)); w.index = w.index.astype(str).str[:10]; out["the 20 worst days of the pair, % of an account at 10 % a year of swing"] = w.reset_index().to_dict("records")
        nt = bots["replay"]; out["the bot held long less short, average"] = round(float((nt.held_long - nt.held_short).mean()), 4); (o.H / "tables/pair.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); pd.concat({k: v for k, v in S.items()}, axis=1).to_csv(o.H / "tables/pair_days.csv.gz", float_format="%.6g")
        for k, v in out.items():
            if "risk" in k: print("\n##", k); print(pd.DataFrame(v).T.to_string())
            elif "worst days" in k: print("\n##", k); print(w.to_string())
            else: print("\n##", k, v)
        print("\n## months to 2021\n" + mo[:"2021-12"].to_string())
