"""Does the size forecast say WHICH of the bot's own trades to take?
  STUDY_CACHE=DIR VENV_PYTHON choose_trades.py make | judge      -> choose_trades.json, choose_trades.md       (make: about 1 minute, cached outside git)
Asked by the study session (2026-12-24). The bot = the replay of v28 without hindsight (../../replay_days.py), its strategies, weights and records unchanged, only read; days 2018-09 to
2021-12-31 (rows after are dropped on reading). A trade = a stretch with a position of one sign, of one strategy on one coin.
RULES, written before any result of this file:
- At a trade's entry, the size expected (share/large_moves.py) over the strategy's usual holding (middle length of its trades ended before the 4-month window; the first of 1, 4, 24 h
  at least as long, 24 h above; fewer than 20 past trades: its bar). The whole trade is taken only if that size is in
    A the upper half, B the upper fifth, of the last year's forecasts of all coins (large_moves.largest).   TWO VARIANTS, no other.
  No forecast that hour: the trade is taken, as the bot does. The money of a trade left out stays idle.
- Costs: 9.5 bps x 0.82 on what is traded, funding as in ../../traded.py; equal shares over the day's coins.
- PASSES if t of the difference with the bot as it is reaches 2.5, the filtered bot brought to the same daily swing (one factor, known only afterwards: said), AND its Sharpe beats 95 of
  100 of 1,000 draws leaving out, strategy by strategy, the same number of trades at random. The gain a day at a 20 % worst fall is shown for both.
- A new question, a new count: 2 variants judged. Shown beside, never chosen from: the same for daily, 4-hour and hourly strategies apart (6 looks), and the gain of a trade by fifth of
  the size expected (3 tables). The forecast had 4 forms before this, none chosen on these trades.
- (Reading fixed before any result: a window's first day is left out, as the replay does; without it the days did not match.)
- Expected: neither passes. Leaving half the trades out loses variety; perhaps something on the hourly ones, whose gain a trade is nearest the cost.
Proof of the reading: the trades put back together must give the replay's days (correlation over 0.999, Sharpe within 0.05), else nothing is judged.
Why this can't leak: the forecast at the hour of entry uses hours closed by then; the usual holding uses trades ended before the window; `largest` compares with the year before."""
import gzip, json, os, sys, warnings; warnings.filterwarnings("ignore")
os.environ.setdefault("STUDY_CACHE", os.path.expanduser("~/study_cache"))
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parents[1]), str(HERE / "share")]
import numpy as np, pandas as pd
import fast, large_moves as lm, replay_days as rd
from replay_days import jr, bt, STEPS
CACHE = Path(os.environ["STUDY_CACHE"]) / "choose_trades.pkl"; Z = pd.Timestamp("2021-12-31 23:59"); BPS = 9.5e-4 * .82
def trades(a):
    """one strategy: (trades, their days): each trade's entry, length, and by day: gross return, share traded, position held; at the strategy's own size"""
    k, spans = a; r = jr.ROWS[k]; hrs = fast.H[r["bar"]]; b = pd.read_csv(jr.up.record_dir(r) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"], parse_dates=["timestamp"]); b = b[b.timestamp <= Z]; b = b[b.coin.isin([c + "USD" for c in fast.COINS])]
    T, D, n = [], [], 0
    for (c, w), g in b.groupby(["coin", "window"]):
        g = g.sort_values("timestamp"); p = g.position.to_numpy(float); s = np.sign(p)
        if not s.any(): continue
        v = g.value.pct_change().fillna(g.value.iloc[0] / 1000 - 1).to_numpy(); m = g.close.pct_change().fillna(0).to_numpy(); q = np.r_[0, p[:-1]]; drift = q * (1 + m) / (1 + v); t = np.abs(p - drift); gross = v + t * bt.engine_cost(c[:-3])
        new = (s != np.r_[0, s[:-1]]) & (s != 0); i = np.where(s != 0, np.cumsum(new), 0); j = np.r_[0, i[:-1]]; turn = (i != j) & (i > 0) & (j > 0)      # i: the trade held after the bar; j: the one that earned over it
        day = g.timestamp.dt.normalize().to_numpy(); e = np.flatnonzero(new); ends = np.r_[[np.flatnonzero(i == x)[-1] for x in range(1, len(e) + 1)]]
        T.append(pd.DataFrame({"id": n + np.arange(1, len(e) + 1), "coin": c[:-3], "entry": g.timestamp.to_numpy()[e] + pd.Timedelta(hours=hrs), "end": g.timestamp.to_numpy()[ends] + pd.Timedelta(hours=2 * hrs), "hours": (ends - e + 1) * hrs, "way": s[e]}))
        old = np.where(j > 0, j, i); x = pd.DataFrame({"id": old, "day": day, "g": gross, "t": np.where(turn, np.abs(drift), t), "p": q * hrs / 24}); y = pd.DataFrame({"id": i, "day": day, "g": 0., "t": np.abs(p), "p": 0.})[turn]; x = pd.concat([x, y]); x = x[(x.id > 0) & (x.day > day[0])]; x["id"] += n;   # the replay counts a window from its second day
        D.append(x.groupby(["id", "day"]).sum().reset_index().assign(coin=c[:-3])); n += len(e)
    T, D = pd.concat(T), pd.concat(D); usual = {}
    out = []
    for step, w, a0, z0 in spans:
        past = T[T.end <= a0].hours; usual = float(past.median()) if len(past) >= 20 else hrs; d = D[(D.day >= a0) & (D.day <= z0)].copy(); d[["g", "t", "p"]] *= w; t = T[T.id.isin(d.id)].assign(usual=usual, step=step, k=k, bar=r["bar"]); out.append((t, d.assign(step=step, k=k)))
    return pd.concat([x for x, _ in out]), pd.concat([x for _, x in out])
def make():
    held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text()); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])})
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); jobs = {}
    for k, hs in held.items():
        k = int(k); a, z = pd.Timestamp(W[k]["test"]["start"]), pd.Timestamp(W[k]["test"]["end"])
        if a > Z: continue
        for h, w in jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls).items(): jobs.setdefault(h, []).append((k, w, a, min(z, Z)))
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(trades, jobs.items()))
    T, D = pd.concat([t for t, _ in R], ignore_index=True), pd.concat([d for _, d in R], ignore_index=True); h1 = fast.panel("1h"); T["h"] = np.select([T.usual <= 1, T.usual <= 4], [1, 4], 24)
    for h in (1, 4, 24):
        S = lm.expected(h1, h); L = {f: lm.largest(S, f) for f in (.2, .4, .5, .6, .8)}; m = T.h == h; at = pd.MultiIndex.from_arrays([(T.entry[m] - pd.Timedelta("1h")).dt.floor("h"), T.coin[m]]); get = lambda x: x.ffill(limit=3).stack().reindex(at).to_numpy()
        T.loc[m, "size"] = get(S)
        for f in L: T.loc[m, f"top{f}"] = get(L[f].astype(float).where(S.notna()))
    pd.to_pickle((T, D), CACHE); print("trades", len(T), "strategies", T.k.nunique(), T.groupby("bar").size().to_dict(), "without a forecast", int(T["size"].isna().sum()), T.entry.min(), T.entry.max())
def judge():
    T, D = pd.read_pickle(CACHE); x = rd.load()[:"2021-12-31"]; c = x.index.get_level_values("coin").str.removesuffix("USD"); day = x.index.get_level_values("day"); F = fast.cs.funding(pd.date_range(day.min(), day.max()), sorted(set(c))); F.index.name = F.columns.name = None; f = F.stack()
    n = x.groupby(level="day").size(); days = n.index; bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].reindex(days).fillna(0)
    D["net"] = D.g - D.t * BPS - D.p * f.reindex(pd.MultiIndex.from_arrays([D.day, D.coin])).fillna(.000237).to_numpy(); D["net"] /= D.day.map(n); T = T.set_index(["k", "step", "id"]); T = T[~T.index.duplicated()]; T["i"] = np.arange(len(T)); ti = T.i.reindex(pd.MultiIndex.from_frame(D[["k", "step", "id"]])).to_numpy().astype(int); di = days.get_indexer(D.day); assert (di >= 0).all()
    from scipy.sparse import csr_matrix
    M = csr_matrix((D.net, (di, ti)), shape=(len(days), len(T))); total = pd.Series(M @ np.ones(len(T)), days); ok = {"correlation": round(float(total.corr(bot)), 5), "sharpe here, replay": [fast.sh(total), fast.sh(bot)]}; print(ok); assert ok["correlation"] > .999 and abs(ok["sharpe here, replay"][0] - ok["sharpe here, replay"][1]) <= .05
    tt = lambda d: round(float(d.mean() / d.std() * len(d) ** .5), 2); rng = np.random.default_rng(0); grp = T.index.get_level_values("k").to_numpy(); out = {"proof": ok, "days": len(days)}; per = np.asarray(M.sum(axis=0)).ravel()
    sizes = np.asarray(csr_matrix((D.p.abs() / D.day.map(n), (di, ti)), shape=M.shape).sum(axis=0)).ravel()
    def line(keep, m):
        base, d = pd.Series(M @ m.astype(float), days), pd.Series(M @ (m & keep).astype(float), days); s = base.std() / d.std(); idx = [np.flatnonzero(m & (grp == g)) for g in np.unique(grp[m])]; left = [int(keep[i].sum()) for i in idx]; R = []
        V = np.zeros((len(T), 1000), np.float32)
        for i, q in zip(idx, left): V[i] = np.argsort(rng.random((len(i), 1000)), axis=0) < q
        Y = M @ V; R = Y.mean(axis=0) / Y.std(axis=0, ddof=1) * 365 ** .5; sh = float(d.mean() / d.std() * 365 ** .5); g = lambda y: fast.distance(y).get("a day at a 20 % fall, %")
        return {"trades taken": int((m & keep).sum()), "of": int(m.sum()), "sharpe, all trades": fast.sh(base), "sharpe, chosen": round(sh, 2), "same number at random, middle": round(float(np.median(R)), 2), "beats, of 100 draws": round(100 * float((sh > R).mean()), 1), "t of the difference at one swing": tt(d * s - base), "a day at a 20 % fall, %: all, chosen": [g(base), g(d)]}
    every = np.ones(len(T), bool); K = {"A upper half": T["top0.5"].ne(0).to_numpy(), "B upper fifth": T["top0.2"].ne(0).to_numpy()}
    for n_, keep in K.items():
        o = out[n_] = {"whole bot": line(keep, every)}; w = o["whole bot"]; o["PASSES"] = bool(w["t of the difference at one swing"] >= 2.5 and w["beats, of 100 draws"] >= 95)
        for b in ("1d", "4h", "1h"): o[b] = line(keep, (T.bar == b).to_numpy())
        for a, v in o.items(): print(n_, a, v)
    f5 = np.where(T["size"].isna(), -1, sum(T[f"top{q}"].fillna(0) for q in (.2, .4, .6, .8))); out["gain a trade by fifth of size expected (0 small, 4 large)"] = {}
    for b in ("1d", "4h", "1h"):
        o = out["gain a trade by fifth of size expected (0 small, 4 large)"][b] = {}
        for q in range(5):
            m = (T.bar == b).to_numpy() & (f5 == q)
            if m.any(): d = pd.Series(M @ m.astype(float), days); o[q] = {"trades": int(m.sum()), "sharpe": fast.sh(d), "t": tt(d), "gain, % of the account in all": round(100 * float(d.sum()), 2), "bps a day held, per dollar": round(1e4 * float(per[m].sum() / sizes[m].sum()), 1)}
        print(b, o)
    (HERE / "choose_trades.json").write_text(json.dumps(out, indent=1) + "\n")
if __name__ == "__main__": make() if sys.argv[1] == "make" else judge()
