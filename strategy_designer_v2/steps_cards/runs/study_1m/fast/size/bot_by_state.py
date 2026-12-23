"""One table: does the bot do better in a coin when that coin is calm?   STUDY_CACHE=DIR VENV_PYTHON size/bot_by_state.py   -> size/bot_by_state.json      (asked by the study session; a table, no rule, no variant)
Written before its result. The replay without hindsight of v28 (the strategies held in each 4 months, honest.held.json.gz), windows to 2021-12-31. EVERY ROW AFTER 2021 IS DROPPED WHEN THE FILE IS READ, before anything is computed.
Equal weights over the strategies held (the replay's own weights need its later windows' files); shown: the link of that book's days with bot_daily.csv.gz, which must be 0.9 or more for the table to speak for the bot.
- By day held: gain net of the engine's costs, bps per unit held, by the coin's state at the midnight before; bets with, and against, the coin's move of the 24 hours before; and the coin's own average taken out (gross).
- By trade: a strategy's stretch of days in one coin, by the state at its entry.
- Error: from the days (the coins of a day count once). A difference calm - agitated under 2 errors is said to be nothing.
- Expected, from the finding: with the move: calm > agitated, clearly (as patterns' follow rules, 53 against -27); against it: the reverse.
Why this can't leak: positions of the close before; state from the hours closed by then."""
import gzip, json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parents[1])]; STOP = "2021-12-31"
def one(k):
    import replay_days as rd
    read = pd.read_csv
    def cut(*a, **kw): b = read(*a, **kw); return b[b.timestamp.astype(str).str[:10] <= STOP] if "timestamp" in b else b
    rd.bt.pd.read_csv = cut
    try: d = rd.bt.book_days(rd.jr.up.record_dir(rd.jr.ROWS[k]), rd.cn.common_record_coins())
    finally: rd.bt.pd.read_csv = read
    assert d.day.max() <= pd.Timestamp(STOP); return k, d
if __name__ == "__main__":
    import replay_days as rd, minutes, fast, sign2; from breaks import limits
    f = rd.CACHE / "bot_to_2021.pkl"; W = json.loads((rd.STEPS / "04_backtest/windows/research_2016.json").read_text()); held = {int(k): v for k, v in json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"].items() if W[int(k)]["test"]["end"] <= STOP}; names = sorted({x for v in held.values() for x in v}); print(len(held), "windows,", len(names), "strategies", flush=True)
    if not f.exists():
        with ProcessPoolExecutor(4) as ex: pd.to_pickle(dict(ex.map(one, names)), f)
    D = pd.read_pickle(f); X = []
    for k, v in held.items():
        a, z = W[k]["test"]["start"], W[k]["test"]["end"]
        for s in v: d = D[s]; d = d[(d.day >= a) & (d.day <= z)]; X.append(d.assign(s=s, k=k, w=1 / len(v)))
    X = pd.concat(X); X["coin"] = X.coin.str.replace("USD$", "", regex=True); bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:STOP]
    book = (X.ret.fillna(0) * X.w).groupby([X.day, X.coin]).sum().groupby(level=0).mean(); y = pd.concat([book, bot], axis=1).dropna(); R = {"link with the bot's days": round(float(y.corr().iloc[0, 1]), 3)}; print(R)
    C = fast.panel("1h")["close"]; q = sign2.ratio(C)[0]; S = (q.lt(limits(q, .2), axis=0) * 1. - q.gt(limits(q, .8), axis=0) * 1.).where(q.notna()); S = S.where(limits(q, .2).notna().to_numpy()[:, None]); mv = np.sign(C / C.shift(24) - 1); mid = lambda z: z[z.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize() + pd.Timedelta("1D"))).stack(); st, mv = mid(S), mid(mv); D1 = C[C.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize())).pct_change(fill_method=None); cr = (D1 - D1.mean()).stack()
    i = pd.MultiIndex.from_arrays([X.day, X.coin]); X["state"], X["mv"], X["cr"] = st.reindex(i).to_numpy(), mv.reindex(i).to_numpy(), cr.reindex(i).to_numpy(); H = X[(X.prev_pos != 0) & X.state.notna()].copy(); H["way"] = np.where(H.prev_pos * H.mv > 0, "with", "against"); N = {1.: "calm", 0.: "between", -1.: "agitated"}
    def tab(Z, num, den, days):
        o = {}; e = {}
        for s, n in N.items():
            z = Z[Z.state == s]; a, b = (z[num] * z.w).groupby(z[days]).sum(), (z[den] * z.w).groupby(z[days]).sum(); m = a.sum() / b.sum(); r = a - m * b; e[n] = (1e4 * m, 1e4 * float((r ** 2).sum() ** .5 / b.sum())); o[n] = [round(e[n][0], 1), "+/-", round(e[n][1], 1)]
        o["calm - agitated, in errors"] = round((e["calm"][0] - e["agitated"][0]) / (e["calm"][1] ** 2 + e["agitated"][1] ** 2) ** .5, 1); return o
    H["size"] = H.prev_pos.abs(); H["gross"] = H.prev_pos * H.cr; H["net"] = H.ret.fillna(0)
    for l, Z in {"all": H, "with the move": H[H.way == "with"], "against it": H[H.way == "against"], "longs": H[H.prev_pos > 0], "shorts": H[H.prev_pos < 0]}.items(): R[f"a day held, {l}: net of the engine's costs, bps"] = tab(Z, "net", "size", "day"); R[f"a day held, {l}: before costs, coin's average out"] = tab(Z.dropna(subset=["cr"]), "gross", "size", "day")
    R["share of the days held, %"] = {n: round(100 * float((H.w * H["size"])[H.state == s].sum() / (H.w * H["size"]).sum())) for s, n in N.items()}
    X = X.sort_values(["s", "k", "coin", "day"]); g = X.groupby(["s", "k", "coin"]); sg = np.sign(X.prev_pos); new = (sg != sg.groupby([X.s, X.k, X.coin]).shift()); X["tr"] = new.cumsum(); on = X[X.prev_pos != 0]; T = on.groupby("tr").agg(day=("day", "first"), state=("state", "first"), way=("prev_pos", "first"), mv=("mv", "first"), w=("w", "first"), net=("ret", "sum"), days=("day", "size"), one=("w", lambda x: 1.)); T = T[T.state.notna()]
    for l, Z in {"all": T, "entered with the move": T[T.way * T.mv > 0], "entered against it": T[T.way * T.mv < 0]}.items(): R[f"a trade, {l}: net, bps"] = {**tab(Z, "net", "one", "day"), "trades": {n: int((Z.state == s).sum()) for s, n in N.items()}}
    for k, v in R.items(): print(k, v)
    (HERE / "bot_by_state.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
