"""Direction 21, part 6: the partial table's account made again with own weights, seats, costs and funding, then tried the other way: is the others' figure made too low, and what carries the gap?
  CACHE=DIR VENV_PYTHON moving_book.py THEIR_moving_FOLDER    -> moving_book.json     (needs moving_fetch.py, moving_positions.py, rebuild_traded.py)
Asked before the result: the others against ours, both at equal costs, without funding, on the same number of coins, on perpetual days only, without each coin, each month; the chance to see such a gap when the
names are drawn again (whole coins, 2,000 draws) and when 30-day blocks are.
Why this can't leak: finished positions; 2022 to 2024; weights from the windows before."""
import hashlib, json, os, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
import rebuild_bot as R
from moving_positions import D, OURS
M = Path(sys.argv[1]); DAYS = pd.date_range("2022-01-01", "2024-12-31"); Wt = pd.read_pickle(Path(os.environ["CACHE"]) / "keep.pkl")[3]; L = json.loads((M / "tables/lists.json").read_text())
sh = lambda x: round(float(x.mean() / x.std() * 365 ** .5), 2)
def table():
    P = []
    for k in range(18, 27):
        a, z = R.W[k]["test"]["start"], R.W[k]["test"]["end"]
        for h, v in Wt[k].items():
            f = M / "days" / (hashlib.md5(h.encode()).hexdigest()[:12] + ".csv.gz")
            if f.exists(): q = pd.read_csv(f, parse_dates=["day"]) if f not in C else C[f]; C[f] = q; q = q[q.window == f"w{k + 1}"]; P.append(pd.DataFrame({"day": q.day, "coin": q.coin.str[:-3], "ret": q.ret.fillna(0) * v, "pos": q.prev_pos.fillna(0) * v, "turn": q.turn.fillna(0) * v}))
    x = pd.concat(P).groupby(["day", "coin"]).sum(); return x
C = {}
if __name__ == "__main__":
    x = table(); s = R.SLIP["slippage_bps"]; U = {n: x[n].unstack().reindex(DAYS) for n in ("ret", "pos", "turn")}; names = U["ret"].columns; have = U["ret"].notna(); eng = pd.Series({c: (R.SLIP["fee_bps"] + s.get(c + "USD", s["default"])) / 1e4 for c in names}); g = U["ret"].fillna(0) + U["turn"].fillna(0) * eng; pos, turn = U["pos"].fillna(0), U["turn"].fillna(0)
    F = pd.DataFrame({c: pd.read_pickle(D / f"f_{c}.pkl").reindex(DAYS) for c in names}); nof = F.isna(); fund = F.where(~nof, np.where(pos > 0, .000237, 0)); per0 = pd.Series({c: pd.read_pickle(D / f"p_{c}.pkl").index[0] for c in names}); last = pd.Series({c: pd.read_pickle(D / f"p_{c}.pkl").index[-1] for c in names})
    def member(k):
        m = pd.DataFrame(False, DAYS, names)
        if k == "fixed": m[[c for c in names if c in OURS]] = True
        else:
            for q, v in L[k].items(): m.loc[q:pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), [p[:-4] for p in v if p[:-4] in names]] = True
        return m & (np.array(DAYS)[:, None] <= last.to_numpy()[None])
    top = member("top12"); A, B = member("a"), member("fixed"); mine = pd.Series({c: c in OURS for c in names})
    def book(m, cost=None, funded=True, each=False):
        now = m & have; was = (m.shift(1, fill_value=False) & have); t = turn * now + pos.abs() * (now != was); c = np.where(top, 9.5e-4, 15e-4) if cost is None else cost; r = g * now - t * c * .82 - (pos * fund * now if funded else 0); n = now.sum(axis=1); return r.div(n.replace(0, np.nan), axis=0).fillna(0) if each else r.sum(axis=1).div(n.replace(0, np.nan)).fillna(0)
    yr = lambda d: {int(y): sh(v) for y, v in d.groupby(d.index.year)}; BK = {"(a)": A, "fixed": B, "(a), ours": A & mine, "(a), the others": A & ~mine}; out = {"the table again": {k: [sh(book(m)), yr(book(m))] for k, m in BK.items()}}
    th = pd.read_csv(M / "judge_partial_daily.csv.gz", index_col=0, parse_dates=True); out["largest gap with their days"] = {c: float((th[c] - book(m)).abs().max()) for c, m in zip(["(a) most traded", "fixed", "(a), ours only", "(a), the others only"], BK.values())}
    o, r = A & mine, A & ~mine; days_held = lambda m: int((pos.abs() > 1e-9).where(m & have, False).sum().sum()); on = lambda m: (m & have)
    out["others, ours: made otherwise"] = {"both at 9.5 bps": [sh(book(r, 9.5e-4)), sh(book(o, 9.5e-4))], "no cost, no funding": [sh(book(r, 0, False)), sh(book(o, 0, False))], "without funding": [sh(book(r, None, False)), sh(book(o, None, False))], "days held without a funding rate on file, of 100": [round(100 * float((nof & (pos.abs() > 1e-9) & on(m)).sum().sum() / max(1, days_held(m))), 2) for m in (r, o)],
        "only a year after its perpetual began": [sh(book(m & (np.array(DAYS)[:, None] >= (per0 + pd.Timedelta("365D")).to_numpy()[None]))) for m in (r, o)], "first 180 days of its perpetual left out": [sh(book(m & (np.array(DAYS)[:, None] >= (per0 + pd.Timedelta("180D")).to_numpy()[None]))) for m in (r, o)],
        "entries and exits of the list free": [sh((lambda now: ((g * now - turn * now * np.where(top, 9.5e-4, 15e-4) * .82 - pos * fund * now).sum(axis=1) / now.sum(axis=1)).fillna(0))(m & have)) for m in (r, o)], "average money held, % of a seat": [round(100 * float(pos.abs().where(on(m)).stack().mean()), 1) for m in (r, o)]}
    K = {n: (book(m, each=True)) for n, m in (("others", r), ("ours", o), ("a", A), ("fixed", B))}; tot = {n: round(100 * float(k.sum().sum()), 2) for n, k in K.items()}; out["sum of days in points at size 1"] = tot; out["coins in all"] = [int(on(m).any().sum()) for m in (r, o)]
    out["the others, coin by coin, points: worst and best"] = {"worst": (100 * K["others"].sum()).sort_values().head(8).round(2).to_dict(), "best": (100 * K["others"].sum()).sort_values().tail(6).round(2).to_dict()}; out["ours inside (a), best and worst"] = {"best": (100 * K["ours"].sum()).sort_values().tail(6).round(2).to_dict(), "worst": (100 * K["ours"].sum()).sort_values().head(4).round(2).to_dict()}
    w = (K["others"].sum()).sort_values().index; out["the others without their worst coins, picked after"] = {n: sh(book(r.where(~names.isin(w[:n]), False).astype(bool) if False else r & ~pd.Series(names.isin(w[:n]), names))) for n in (1, 2, 3, 5)}; b = (K["ours"].sum()).sort_values().index[::-1]; out["ours without their best coins, picked after"] = {n: sh(book(o & ~pd.Series(names.isin(b[:n]), names))) for n in (1, 2, 3, 5)}
    a_, f_ = book(A), book(B); mo = (f_ / f_.std() - a_ / a_.std()).groupby(DAYS.to_period("M")).sum().sort_values(); out["fixed less (a), each at the same swing: months, best for fixed"] = {str(k): round(float(v), 2) for k, v in mo.tail(4).items()}; out["months fixed is ahead, of 36"] = int((mo > 0).sum())
    def without(per): k = ~DAYS.to_period("M").isin(per); return [sh(a_[k]), sh(f_[k])]
    out["(a), fixed without fixed's best 1, 2, 3 months of difference"] = [without(mo.index[-n:]) for n in (1, 2, 3)]; out["others, ours without the 3 months where ours are most ahead"] = (lambda p, q: (lambda m3: [sh(p[~DAYS.to_period("M").isin(m3)]), sh(q[~DAYS.to_period("M").isin(m3)])])((q / q.std() - p / p.std()).groupby(DAYS.to_period("M")).sum().sort_values().index[-3:]))(book(r), book(o))
    rng = np.random.default_rng(1); s_ = lambda y: y.mean(0) / y.std(0, ddof=1) * 365 ** .5
    def blocks(p, q): Z = np.c_[p, q][:1080].reshape(36, 30, 2); d = [np.subtract(*s_(Z[rng.integers(0, 36, 36)].reshape(-1, 2))) for _ in range(2000)]; return {"difference": round(float(np.subtract(*s_(np.c_[p, q]))), 2), "error": round(float(np.std(d)), 2), "draws at 0 or more, of 100": round(100 * float(np.mean(np.array(d) >= 0)), 1)}
    out["others less ours"] = blocks(book(r), book(o)); out["(a) less fixed"] = blocks(a_, f_); now = A & have; net = K["a"].mul(now.sum(axis=1), axis=0).to_numpy(); nw = now.to_numpy().astype(float); lab = mine.to_numpy(); act = now.any().to_numpy(); idx = np.flatnonzero(act); draws = []
    for _ in range(2000):
        l = np.zeros(len(names), bool); l[rng.choice(idx, int((lab & act).sum()), replace=False)] = True; f = lambda z: (net[:, z].sum(1) / np.maximum(nw[:, z].sum(1), 1)); draws.append(sh(pd.Series(f(l))) - sh(pd.Series(f(~l & act))))
    real = sh(pd.Series(net[:, lab & act].sum(1) / nw[:, lab & act].sum(1))) - sh(pd.Series(net[:, ~lab & act].sum(1) / nw[:, ~lab & act].sum(1))); out["names drawn at random inside (a): ours less others"] = {"real": round(real, 2), "as large by chance, of 100": round(100 * float(np.mean(np.array(draws) >= real)), 1), "error of the names alone": round(float(np.std(draws)), 2)}
    # second look, after the first table: symmetric months, and newcomers against established seats
    def both(p, q, n): z = (q / q.std() - p / p.std()).groupby(DAYS.to_period("M")).sum().sort_values().index; k = ~DAYS.to_period("M").isin(list(z[:n]) + list(z[-n:])); return [sh(p[k]), sh(q[k])]
    out["without the 1, 2, 3 months best AND worst for the difference"] = {"others, ours": [both(book(r), book(o), n) for n in (1, 2, 3)], "(a), fixed": [both(a_, f_, n) for n in (1, 2, 3)]}
    seat = member("a"); Q = DAYS.to_period("Q"); byq = seat.groupby(Q).max(); before = {}
    v = pd.DataFrame({c: pd.concat([pd.read_pickle(D / f"p_{c}.pkl").dollars]) for c in names}); run = pd.DataFrame(0, byq.index, names)
    for i, q in enumerate(byq.index): run.loc[q] = np.where(byq.loc[q], (run.iloc[i - 1] + 1) if i else 1, 0)
    sat = run.reindex(Q).set_index(DAYS); y1 = DAYS >= "2023-01-01"; g2 = {}
    for nm, mm in (("all", A), ("ours", o), ("others", r)):
        e, w_ = mm & (sat >= 4), mm & (sat < 4); g2[nm] = {"on the list 4 quarters in a row or more": sh(book(e)[y1]), "less": sh(book(w_)[y1]), "seats a day": [round(float((x_ & have)[y1].sum(axis=1).mean()), 1) for x_ in (e, w_)]}
    out["2023-24, by how long a coin has sat (known at the time)"] = g2; out["by place: 12 most traded, the 13 others"] = {nm: [sh(book(mm & top)), sh(book(mm & ~top))] for nm, mm in (("ours", o), ("others", r))}
    out["our coins when NOT among the 25 most traded"] = [sh(book(B & ~A)), yr(book(B & ~A))]; out["others less ours, by year"] = {y: [sh(book(r)[DAYS.year == y]), sh(book(o)[DAYS.year == y])] for y in (2022, 2023, 2024)}
    out["others that sat 12 quarters, ours that did (picked after)"] = [[c for c in names if byq[c].all() and mine[c] == t] for t in (False, True)]
    print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
