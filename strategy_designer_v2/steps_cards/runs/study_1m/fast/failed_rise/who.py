"""Dig 10, third look, 3: who trades around a new high that holds, in the hard years against the others?   VENV_PYTHON who.py fetch | read   -> who_25, who_50 .json, .md (the 25 largest first, asked by the study session before the read)
EVENTS: look.py's HELD (a new 20-day high on day t, not lost at t+1 to t+3; known at the close of t+3), 50 pairs of the time, perpetuals. HARD = 2022, 2025, 2026. OTHERS = 2023 and 2024 (open contracts and accounts begin in 2021-12: 2021 is beside, where the thing exists).
DATA: dollars, hurried buyers and spot (later/data.py), funding (paid by longs), and Binance's daily files of open contracts and accounts (`metrics`), last row of each day, for every pair of the time and every day it is in the list or 30 days around (fetch -> /root/later/metrics.pkl).
TEN THINGS, each LESS THE AVERAGE COIN OF THE TIME on the same days. DURING the rise (t to t+3, against the 20 days before t): dollars traded on the perpetual | share of the dollars traded on spot | share of the hurried side that buys | open contracts, in coins, from t-1 to t+3 | funding a day | accounts long over short | large accounts' long over short, by size.
 AFTER (t+3 to t+8; never a condition): open contracts | dollars | funding.
READ: average in the hard years, in the others, the difference in errors (blocks of 20 days, one vote a day); and for the seven known at t+3 the rank link with the coin's own next 5 days, in each kind.
MARK: it says WHO if the two kinds differ by 2.5 errors AND it goes with what follows the same way in both kinds by 2 errors. 10 things: luck gives about 0.1 difference of 2.5.
GUESSES: hard years: the high is made by closed shorts (open contracts grow less, or fall), with less spot; more accounts short; hurried buyers the same; after it, open contracts fall in the hard years and grow in the others. I expect one difference seen and no thing that passes the mark.
4 A CHECK OF A38 ITSELF, asked by plain.py, where buying the coins at a high shows nothing of the kind (the coin's part +36, +23, -15 bps a day in 2022, 2025, 2026): the coin's own move day by day from the first high, days 1 to 8, for ALL first highs, held or not (no selection), hard and others. If A38 is a turn, it shows here as days 4 to 8 under 0 in the hard years. If it does not, A38 comes from choosing the coins that had just risen for 3 days.
CAN'T LEAK: observation; the seven are known at the close of t+3; nothing after 2026-08-31 is asked for."""
import io, json, sys, zipfile; from look import *
MF = L0 / "metrics.pkl"; HARD = (2022, 2025, 2026)
def fetch():
    sys.path[:0] = [str(HERE.parent / x) for x in ("events",)] + [str(HERE.parent), str(HERE.parents[1])]; import os; os.environ.setdefault("STUDY_CACHE", "/root/study_cache"); import prices as PX; from concurrent.futures import ThreadPoolExecutor
    c, m, a, z = times(*data())["perp"]; w = (m.rolling(61, center=True, min_periods=1).max() > 0) & c.notna(); w = w["2021-12-01":"2026-08-31"]; J = [(p, str(d.date())) for d, p in w.stack()[lambda s: s].index]; print(len(J), "coin-days", flush=True)
    K = ["sum_open_interest", "count_long_short_ratio", "sum_toptrader_long_short_ratio"]
    def one(j):
        try:
            b = PX._z(f"https://data.binance.vision/data/futures/um/daily/metrics/{j[0]}/{j[0]}-metrics-{j[1]}.zip")
            if not b: return None
            q = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(q.open(q.namelist()[0])).sort_values("create_time").iloc[-6:]; return [float(pd.to_numeric(d[k], errors="coerce").replace(0, np.nan).dropna().iloc[-1]) if pd.to_numeric(d[k], errors="coerce").replace(0, np.nan).notna().any() else np.nan for k in K]
        except Exception: return None
    R = {}
    with ThreadPoolExecutor(48) as ex:
        for i in range(0, len(J), 10000):
            for j, v in zip(J[i:i + 10000], ex.map(one, J[i:i + 10000])): R[j] = v
            print(i + 10000, sum(v is None for v in R.values()), "missing", flush=True)
    d = pd.DataFrame.from_dict({k: v for k, v in R.items() if v}, orient="index", columns=["oi", "all", "large"]); d.index = pd.MultiIndex.from_tuples(d.index); d = {k: d[k].unstack(0) for k in d}
    for k in d: d[k].index = pd.to_datetime(d[k].index)
    pd.to_pickle(d, MF)
def check(D):
    vote = lambda s: s.groupby(level=0).mean(); f = lambda v: f"{v.mean():+.0f} ({v.mean() / err(v):+.1f})" if len(v) > 9 else ""
    Q = {"hard": {}, "others": {}, "others, 2018 to 2021": {}}; parts = []
    for c_, m_, a_, z_ in times(*D).values():
        r = c_.ffill().pct_change(fill_method=None); o1 = r.sub(r.where(m_).mean(axis=1), axis=0); _, _, N_ = events(c_, m_)
        for d in range(1, 9): parts.append((d, vote(o1.shift(-d).where(N_)[a_:z_].stack())))
    for d in range(1, 9): v = pd.concat([s for k, s in parts if k == d]) * 1e4; Q["hard"][d] = f(v[v.index.year.isin(HARD)]); Q["others"][d] = f(v[~v.index.year.isin(HARD)]); Q["others, 2018 to 2021"][d] = f(v[v.index.year < 2022])
    tot = {}
    for lab, (i, j_) in {"days 1 to 3": (1, 3), "days 4 to 8": (4, 8)}.items():
        v = []
        for c_, m_, a_, z_ in times(*D).values(): fz = c_.ffill(); w = fz.shift(-j_) / fz.shift(-(i - 1)) - 1; w = w.sub(w.where(m_).mean(axis=1), axis=0); v.append(vote(w.where(events(c_, m_)[2])[a_:z_].stack()))
        v = pd.concat(v) * 1e4; tot[lab] = {**{k: f(v[v.index.year.isin(y)]) for k, y in {"hard": HARD, "others": (2018, 2019, 2020, 2021, 2023, 2024)}.items()}, **{str(y): f(v[v.index.year == y]) for y in range(2018, 2027)}}
    return Q, tot
def read(first=50):
    D = data(); c, m50, a, z = times(*D)["perp"]; m = times(*D, first)["perp"][1]; P, S = D[1], D[0]; Mx = pd.read_pickle(MF); Fd = pd.read_pickle(L0 / "funding.pkl"); g = lambda d: d.reindex(index=c.index, columns=c.columns); val, buy = g(P["value"]), g(P["buy"]); spot = pd.DataFrame({p: S["value"][q] if (q := base(p) + "USDT") in S["value"] else np.nan for p in c.columns}, index=S["value"].index).reindex(c.index).fillna(0).where(val.notna()); oi, al, la = (np.log(g(Mx[k])) for k in ("oi", "all", "large")); fu = g(Fd)
    now = lambda x: x.rolling(4, min_periods=3).mean(); use = lambda x: x.rolling(20, min_periods=15).mean().shift(4); lv = np.log(val); sh = spot / (spot + val); hb = buy / val
    X = {"dollars, log": now(lv) - use(lv), "spot share, points": 100 * (now(sh) - use(sh)), "hurried buyers, points": 100 * (now(hb) - use(hb)), "open contracts, %": 100 * (oi - oi.shift(4)), "funding, bps a day": 1e4 * (now(fu) - use(fu)), "accounts long, %": 100 * (al - al.shift(4)), "large long, %": 100 * (la - la.shift(4)), "AFTER open contracts, %": 100 * (oi.shift(-5) - oi), "AFTER dollars, log": lv.rolling(5).mean().shift(-5) - now(lv), "AFTER funding, bps a day": 1e4 * (fu.rolling(5).mean().shift(-5) - now(fu))}
    _, G, N = events(c, m); W, co = moves(c, m); own = W[5].sub(W[5].where(m50).mean(axis=1), axis=0); O = {}; vote = lambda s: s.groupby(level=0).mean(); kind = {"hard": HARD, "others": (2023, 2024), "2021": (2021,), **{str(y): (y,) for y in range(2022, 2027)}}; f = lambda v: f"{v.mean():+.2f} ({v.mean() / err(v):+.1f})" if len(v) > 9 else ""
    for n, x in X.items():
        e = x.sub(x.where(m50).mean(axis=1), axis=0).where(G)[a:z].stack(); v = vote(e); q = O[n] = {k: f(v[v.index.year.isin(y)]) for k, y in kind.items()}; h, o = (v[v.index.year.isin(kind[k])] for k in ("hard", "others")); q["hard less others, errors"] = round(float((h.mean() - o.mean()) / np.hypot(err(h), err(o))), 1)
        if n[:5] != "AFTER":
            j = pd.concat([e, own.where(G)[a:z].stack()], axis=1, keys=["x", "y"]).dropna()
            for k in ("hard", "others"): w = j[j.index.get_level_values(0).year.isin(kind[k])]; r = float(w.rank().corr().iloc[0, 1]); b = [g_ for _, g_ in w.groupby((w.index.get_level_values(0) - pd.Timestamp("2018-01-01")).days // 20)]; rg = np.random.default_rng(0); se = np.std([pd.concat([b[i] for i in rg.integers(0, len(b), len(b))]).rank().corr().iloc[0, 1] for _ in range(300)]); q[f"link, {k}"] = f"{r:+.2f} ({r / se:+.1f})"; q[f"_{k}"] = r / se
            q["WHO"] = bool(abs(q["hard less others, errors"]) >= 2.5 and q["_hard"] * q["_others"] > 0 and min(abs(q["_hard"]), abs(q["_others"])) >= 2)
    Q, tot = check(D)
    O["A38 without choosing: own move by day after the first high, bps"] = Q; O["A38 without choosing: sums"] = tot
    cols = ["hard", "others", "hard less others, errors", "link, hard", "link, others", "2021", "2022", "2023", "2024", "2025", "2026"]; md = ["| less the average coin | " + " | ".join(cols) + " |", "|" + "---|" * (len(cols) + 1)] + [f"| {n}{' **WHO**' if q.get('WHO') else ''} | " + " | ".join(str(q.get(k, "")) for k in cols) + " |" for n, q in O.items() if n[:3] != "A38"] + [""] + [f"- {k}: {json.dumps(v)}" for k, v in O.items() if k[:3] == "A38"]; print("\n".join(md)); (HERE / f"who_{first}.md").write_text("\n".join(md) + "\n"); (HERE / f"who_{first}.json").write_text(json.dumps(O) + "\n")
if __name__ == "__main__": {"fetch": fetch, "read": lambda: [read(25), read(50)], "check": lambda: print(json.dumps(check(data()), indent=0))}[sys.argv[1]]()
