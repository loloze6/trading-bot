"""Blind job of 25 December (evening): the ideas our loop GROWS, held together. Do they bring anything the bot does not already hold? The author's held.py, held.json, grown.*, finding 92 and the last sections of twins_step5/later/RUN.md NOT opened before this file's figures are committed.
  CACHE=DIR GR=DIR_of_fast_extracted EC=engine_cost.json VENV_PYTHON -W ignore grown_own.py    -> grown_own.json
WRITTEN BEFORE ANY GAIN IS READ.
WHO. Of the 180 plans drawn at random (draw.csv 100, draw2.csv 80): those whose idea file says it comes from another idea (`source-idea:`) or from a pattern seen in a backtest (`source:` naming a backtest). TradingView and briefs are not grown. 86, all in draw.csv; refused ones in. grown_roots.csv (made from the idea files): parent, its step 5 answer, the root idea, the run it was born in.
FAMILY = the root idea at the start of the track (its file name). PART "clean": root born since 2026-11-24 (first commit of the root's run, asked of GitHub, UTC) and the parent's step 5 answer not `confirmed`, in the run the idea was written in (else in the run where it exists).
GAIN of a plan a day = average over the day's coins of its gain, the engine's cost given back (checked: engine_cost.json to the fifth decimal) and ours taken: spread/by_coin.csv, coin and year; before 2022 the coin's first known; a coin without, the dearest. The first day of each window has no line: 0. Funding is in none.
SIZE. Each plan divided by its own swing on its days to 2021-12-31; a family = average of its plans, divided again by its own swing to 2021; the book = average of families, brought to 10 % a year on its days to 2021. Nothing after 2021 enters a size. A plan with under 100 days of gain or loss before 2022 cannot be sized: left out, said.
READ, 2022-01-01 to 2026-08-31: Sharpe and bps of the account a day, all and by year; errors by months drawn again, by families drawn again, by both; worst fall as it comes and at 10 % a year; link with the replay's days (bot_days.csv.gz, our cost), days and weeks; what is left without it (line fitted on 2022-26; and the slope known at the end of 2021); the bot with a quarter of the risk in the book, less the bot; and the same without bitcoin and the average coin.
WHAT I WOULD SAY. "Brings something" if what is left without the bot is over 2 errors, months and families drawn together. "Not shown" otherwise.
CAN MISLEAD (said now): these ideas were grown by reading backtests of ALL years, 2022-26 in: the plans are drawn at random, the IDEAS were not written blind. The part "clean" lowers this, it does not remove it: a refused parent's record was read too.
Why this can't leak: sizes end in 2021; no day after 2026-08-31 is in the files (asserted)."""
import json, os; from pathlib import Path
import numpy as np, pandas as pd
G = Path(os.environ["GR"]); C = Path(os.environ["CACHE"]); H = Path(__file__).resolve().parent; END = pd.Timestamp("2026-08-31"); CUT = "2021-12-31"
BORN = {"pilot_panic_run": "2026-11-25", "night7_": "2026-11-24", "night7c_": "2026-11-24", "night8_": "2026-11-25", "night10_": "2026-11-28", "night11_": "2026-11-29", "loop2026": "2026-12-03", "night2026": "2026-12-03", "n1217_": "2026-12-17", "night6_": "2026-11-23"}
sh = lambda x: float(x.mean() / x.std() * 365 ** .5)
def fall(x): v = (1 + x).cumprod(); return float((1 - v / v.cummax().clip(lower=1)).max())
def cost():
    K = pd.read_csv(G / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(str(v).split("±")[0]) if isinstance(v, str) else np.nan).bfill(axis=1).ffill(axis=1) / 1e4; K.columns = K.columns.astype(int); return K
def plan(n, K, E):
    d = pd.read_csv(G / f"twins_step5/later/made/{n:03d}.days.csv.gz", parse_dates=["day"]); assert d.day.max() <= END; c = d.coin.str[:-3]; y = d.day.dt.year.clip(lower=2022); own = K.stack(); own = own.reindex(pd.MultiIndex.from_arrays([c, y])).to_numpy(); mx = y.map(K.max()).to_numpy(); own = np.where(np.isnan(own), mx, own); d["raw"] = d.ret + d.turn * c.map(E).to_numpy(); d["net"] = d.raw - d.turn * own
    g = d.groupby("day")[["net", "raw", "ret", "turn", "prev_pos"]].mean(); g["gross"] = d.prev_pos.abs().groupby(d.day).mean(); return g.reindex(pd.date_range(g.index.min(), END)).fillna(0)
def main():
    K = cost(); E = json.loads(Path(os.environ["EC"]).read_text()); E["PEPE"] = E["1000PEPE"]; T = pd.read_csv(H / "grown_roots.csv"); T["fam"] = T.root; b = lambda s: min([v for r in str(s).split() for k, v in BORN.items() if r.startswith(k)] or ["2026-11-01"]); T["born"] = T.root_runs.map(b); st = T.parent_status.where(T.parent_status.notna() & (T.parent_status != ""), T.all_status); T["st"] = st; T["clean"] = (T.born >= "2026-11-24") & (st != "confirmed")
    D = {n: plan(n, K, E) for n in T.n}; out = {}; few = [n for n in T.n if (D[n].net[:CUT] != 0).sum() < 100]; out["left out: under 100 days of gain or loss before 2022"] = few; T = T[~T.n.isin(few)]
    B = pd.read_csv(G / "pull/tables/bot_days.csv.gz", parse_dates=["day"]); bot = B[B.book == "replay"].set_index("day").gain_our_cost.reindex(pd.date_range("2018-09-02", END)).fillna(0); P = pd.read_pickle(C / "opp_raw.pkl")["close"].pct_change(fill_method=None); s = pd.read_pickle(C / "opp_spot.pkl")["close"].pct_change(fill_method=None); names = [c for c in K.index if c in P or "1000" + c in P]; mk = P[[c if c in P else "1000" + c for c in names]]; mkt = pd.DataFrame({"btc": P.BTC, "avg": mk.mean(axis=1)}).loc["2022":END].fillna(0)
    def series(U, col="net", two=True):
        F = {}
        for f, g in U.groupby("fam"):
            X = pd.concat([D[n][col] / D[n].net[:CUT].std() for n in g.n], axis=1); x = X.mean(axis=1); F[f] = x / (X.mean(axis=1)[:CUT].std() if two else 1)
        return pd.DataFrame(F)
    def lev(F): return .1 / 365 ** .5 / F.mean(axis=1)[:CUT].std()
    def errs(F, f, k=3000, seed=1):
        """f(book, months' days) by months, by families, by both"""
        r = np.random.default_rng(seed); Z = F.loc["2022":]; m = Z.index.to_period("M"); I = [np.flatnonzero(m == q) for q in m.unique()]; A = Z.to_numpy(); O = []
        for mo, fa in ((1, 0), (0, 1), (1, 1)):
            V = []
            for _ in range(k):
                i = np.concatenate([I[j] for j in r.integers(0, len(I), len(I))]) if mo else np.arange(len(A)); w = np.bincount(r.integers(0, A.shape[1], A.shape[1]), minlength=A.shape[1]) if fa else np.ones(A.shape[1]); V.append(f(A[i] @ w / w.sum(), i))
            O.append(np.std(V, axis=0))
        return O
    for name, U in (("all grown", T), ("clean: root since 24 November, parent not confirmed", T[T.clean]), ("the others", T[~T.clean]), ("all, family = brief number of the plan (sensitivity)", T.assign(fam=T.id.str[:3])), ("clean, run dates by Paris time (night6 in)", T[(T.clean) | ((T.born == "2026-11-23") & (T.st != "confirmed"))])):
        F = series(U); l = lev(F); x = F.mean(axis=1) * l; z = x["2022":]; bz = bot.loc["2022":]; bp = bz.to_numpy(); r = {"plans, families": [len(U), F.shape[1]], "Sharpe to 2021 (days used for size)": round(sh(x[:CUT]), 2)}
        S = lambda y, i: y.mean() / y.std() * 365 ** .5; e = errs(F, lambda y, i: [S(y, i), 1e4 * l * y.mean()]); r["2022-26: Sharpe; bps a day"] = [round(sh(z), 2), round(1e4 * z.mean(), 2)]; r["errors by months, families, both: Sharpe; bps"] = [[round(float(q[j]), 2) for q in e] for j in (0, 1)]
        r["by year: Sharpe, bps a day (error by months), error by families"] = {}
        for y in range(2022, 2027):
            q = z[str(y)]; m = q.resample("MS").mean(); fy = (F.loc[str(y)].mean() * l * 1e4); rr = np.random.default_rng(2); r["by year: Sharpe, bps a day (error by months), error by families"][y] = [round(sh(q), 2), round(1e4 * q.mean(), 2), round(1e4 * float(m.std() / len(m) ** .5), 2), round(float(np.std([fy.to_numpy()[rr.integers(0, len(fy), len(fy))].mean() for _ in range(2000)])), 2)]
        r["worst fall, %: at 10 % on the days to 2021; at 10 % of its own 2022-26"] = [round(100 * fall(z), 1), round(100 * fall(z * .1 / 365 ** .5 / z.std()), 1)]; r["swing a year since 2022, %"] = round(100 * float(z.std() * 365 ** .5), 1)
        w = pd.concat({"x": z, "b": bz}, axis=1); W7 = w.resample("7D").sum(); r["link with the replay: days, weeks, months; to 2021, days"] = [round(float(w.corr().iloc[0, 1]), 2), round(float(W7.corr().iloc[0, 1]), 2), round(float(w.resample("MS").sum().corr().iloc[0, 1]), 2), round(float(np.corrcoef(x["2018-09-02":CUT], bot[:CUT])[0, 1]), 2)]
        def left(y, i): q = bp[i]; k = np.cov(y, q)[0, 1] / q.var(ddof=1); u = y - k * q; return [u.mean() / u.std() * 365 ** .5, 1e4 * l * u.mean()]
        a = left(F["2022":].mean(axis=1).to_numpy(), np.arange(len(z))); e = errs(F, left); r["left without the replay: Sharpe, bps a day"] = [round(float(v), 2) for v in a]; r["its errors by months, families, both: Sharpe; bps"] = [[round(float(q[j]), 2) for q in e] for j in (0, 1)]
        k0 = np.cov(x["2018-09-02":CUT], bot[:CUT])[0, 1] / bot[:CUT].var(); u = z - k0 * bz; r["left, slope known at the end of 2021: Sharpe, bps"] = [round(sh(u), 2), round(1e4 * u.mean(), 2)]
        V = np.column_stack([np.ones(len(z)), bp, mkt.reindex(z.index).fillna(0).to_numpy()]); q = np.linalg.lstsq(V, z.to_numpy(), rcond=None)[0]; u = z - V[:, 1:] @ q[1:]; V2 = V[:, [0, 2, 3]]; q2 = np.linalg.lstsq(V2, z.to_numpy(), rcond=None)[0]; u2 = z - V2[:, 1:] @ q2[1:]; r["left without the replay, bitcoin and the average coin: Sharpe, bps; slopes"] = [round(sh(u), 2), round(1e4 * u.mean(), 2), [round(float(v), 3) for v in q[1:]]]; r["left without bitcoin and the average coin only: Sharpe, bps"] = [round(sh(u2), 2), round(1e4 * u2.mean(), 2)]
        sb = .1 / 365 ** .5 / bot[:CUT].std(); R = {}
        def add(y, i): bb = bp[i] * sb; return S(.75 * bb + .25 * y * l, i) - S(bb, i)
        e = errs(F, lambda y, i: [add(y, i)]); r["bot, and bot with a quarter of the risk in the book: Sharpe, gain, errors (months, families, both)"] = [round(sh(bz), 2), round(float(add(F["2022":].mean(axis=1).to_numpy(), np.arange(len(z)))), 2), [round(float(q[0]), 2) for q in e]]
        for c, t in (("raw", "before any cost"), ("ret", "at the engine's cost")): y = (series(U, c).mean(axis=1) * l)["2022":]; r[f"{t}: Sharpe, bps"] = [round(sh(y), 2), round(1e4 * y.mean(), 2)]
        fz = (F["2022":].mean() * l * 1e4).sort_values(); y = (series(U, two=False).mean(axis=1)); r["families above 0; best and worst, bps a day in the book x families"] = [int((fz > 0).sum()), [[k[:40], round(v, 1)] for k, v in fz.iloc[[0, 1, 2, -3, -2, -1]].items()]]; r["without its best family; its best 10 days out: Sharpe"] = [round(sh(F.drop(columns=fz.index[-1])["2022":].mean(axis=1)), 2), round(sh(z.drop(z.nlargest(10).index)), 2)]
        ne = pd.concat([D[n].prev_pos / D[n].net[:CUT].std() for n in U.n], axis=1)["2022":].mean(axis=1); gr = pd.concat([D[n].gross / D[n].net[:CUT].std() for n in U.n], axis=1)["2022":].mean(axis=1); r["held net over held in all, 2022-26"] = round(float(ne.mean() / gr.mean()), 2); q = pd.concat([D[n].net / D[n].net[:CUT].std() for n in U.n], axis=1).mean(axis=1); r["equal risk a PLAN: Sharpe 2022-26"] = round(sh(q["2022":]), 2); out[name] = r
        print("\n###", name); [print("  ", k, ":", json.dumps(v)) for k, v in r.items()]
    out["plans"] = T[["n", "id", "how", "st", "fam", "born", "clean"]].to_dict("records"); print(few); (H / "grown_own.json").write_text(json.dumps(out, indent=1) + "\n")
main()
