"""Do three states of the crowd say which of the BOT'S OWN new bets to leave out? Days to 2021.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/bot_bets.py
Written before any result (2026-12-24). The bot = its replay without hindsight (replay_days.py: the strategies held in each 4 months, their weights from the months before), here bet by bet: daily, 4-hour
and hourly strategies, each at its own decision time. A bet = a stretch of one strategy on one coin with a position of one sign; left out = never entered. Three conditions, variants 31 to 33:
 31 panic    the average coin fell 3 of its swings in 4 h in the last 24 h (all_panic). NO NEW SHORT, on any coin. Reason: who sells after a panic sells to those who buy it back.
 32 excited  the coin moved 3 swings in 4 h, either way, on 3 x its usual dollars in the last 24 h (excited). NO NEW SHORT on that coin. Reason: a coin everybody looks at is bought, few can sell it short.
 33 small    over 24 h the coin moved 1.5 swings on trades of under 0.8 x their usual size, in the last 24 h (small). NO NEW BET IN THE WAY OF THE MOVE. Reason: when small traders make the move, it is late.
THE BAR: t 3.3 (33 variants) on the daily DIFFERENCE between the bot with the condition and the bot plain, the first brought to the swing of the second; better in at least 3 of the 4 years 2018 to 2021;
and fewer than 5 of 100 random removals (1,000 draws) as good: the same NUMBER of bets taken out at random among the bets of the same bar size, same way, same year (their difference in the same measure).
Fewer than 100 bets left out: too few to say, whatever t is.
Costs as in bot_daily.csv.gz: 9.5 bps x 0.82 on what is traded, funding (a short receives nothing where no rate is on file). Check first: the plain bot rebuilt here must follow bot_daily.csv.gz (correlation over 0.99).
Expected: 31 and 32 leave out bets that lose, but few of them; the difference is small, t under 2. The bot's bets to 2021 were found on these years, so there is little left to repair in them.
Known bias: these are our 25 coins, alive in 2026 (BRIEFS rule 17): leaving out shorts is flattered by it. If one passes, that is the first thing to attack.
Why this can't leak: a record's row is stamped by its bar's start and its position is decided at its close; the state is the one of the last hour closed at that time; rows from 2022 are cut when read."""
import gzip, json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd, scipy.sparse as sp
import crowd as K; fast = K.fast; import replay_days as rd
jr, bt, cn = rd.jr, rd.bt, rd.cn; Z = pd.Timestamp("2022-01-01"); LEN = {"1d": 24, "4h": 4, "1h": 1}; COST = 9.5e-4 * .82
def one(k):
    r = jr.ROWS[k]; jr.common(k); b = pd.read_csv(jr.up.record_dir(r) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"]); b["t"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None); b = b[(b.t < Z) & b.coin.isin([c + "USD" for c in fast.COINS])]
    b["position"] = b.position.fillna(0.0); b = b.sort_values(["coin", "window", "t"]); g = b.groupby(["coin", "window"]); b["turn"] = bt.traded(b.position, g.position.shift(1), g.close.pct_change(), g.value.pct_change()); b["ret"], b["prev"] = g.value.pct_change(), g.position.shift(1); s = np.sign(b.position)
    new = (s != g.position.shift(1).fillna(0).pipe(np.sign)) | (b.coin != b.coin.shift()) | (b.window != b.window.shift()); b["id"] = new.cumsum().where(s != 0); b["bet"] = b.groupby(["coin", "window"]).id.shift(1).where(b.prev.fillna(0) != 0).fillna(b.id)      # a bar's result belongs to the bet carried into it; else to the one just entered
    L = b[s != 0].groupby("id").agg(at=("t", "first"), coin=("coin", "first"), way=("position", lambda x: float(np.sign(x.iloc[0])))); L["at"] += pd.Timedelta(hours=LEN[r["bar"]]); L["strategy"], L["bar"] = k, r["bar"]
    b = b.dropna(subset=["ret"]).drop_duplicates(["coin", "t"]); b["day"] = b.t.dt.normalize(); b["gross"] = b.ret + b.turn * b.coin.str[:-3].map({c: bt.engine_cost(c) for c in b.coin.str[:-3].unique()}); d = b.assign(hold=b.prev.fillna(0) * LEN[r["bar"]] / 24, bet=b.bet.fillna(-1)).groupby(["day", "coin", "bet"], as_index=False)[["gross", "turn", "hold"]].sum(); d["strategy"] = k; return L.reset_index(), d
def ledger():
    f = K.Path(os.environ["STUDY_CACHE"]) / "bot_bets.pkl"
    if f.exists(): return pd.read_pickle(f)
    held = {int(k): v for k, v in json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"].items()}; W = json.loads((rd.STEPS / "04_backtest/windows/research_2016.json").read_text()); held = {k: v for k, v in held.items() if W[k]["test"]["end"] < "2022"}
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, sorted({h for v in held.values() for h in v}), chunksize=2))
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); D = pd.concat([d for _, d in R]); out = []
    for k, hs in held.items(): w = jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls); x = D[(D.day >= W[k]["test"]["start"]) & (D.day <= W[k]["test"]["end"]) & D.strategy.isin(list(w))].copy(); x["w"] = x.strategy.map(dict(w.items())); out.append(x)
    r = pd.concat([l for l, _ in R]), pd.concat(out); pd.to_pickle(r, f); return r
if __name__ == "__main__":
    L, D = ledger(); D = D.copy(); D["c"] = D.coin.str[:-3]; days = pd.date_range(D.day.min(), D.day.max()); Fu = fast.cs.funding(days, fast.COINS).stack().rename("f"); fu = Fu.reindex(pd.MultiIndex.from_arrays([D.day, D.c])).to_numpy(); fu = np.where(np.isnan(fu), np.where(D.hold > 0, .000237, 0), fu)
    n = D.groupby("day").coin.nunique(); D["net"] = (D.gross - D.turn * COST - D.hold * fu) * D.w / D.day.map(n); L = L.merge(D.loc[D.bet >= 0, ["strategy", "bet"]].drop_duplicates(), left_on=["strategy", "id"], right_on=["strategy", "bet"]).reset_index(drop=True)
    key = {k: i for i, k in enumerate(zip(L.strategy, L.id))}; q = D[D.bet >= 0]; row = np.array([key[k] for k in zip(q.strategy, q.bet)]); X = sp.csr_matrix((q.net.to_numpy(), (row, (q.day - days[0]).dt.days.to_numpy())), shape=(len(L), len(days))); base = D.groupby("day").net.sum().reindex(days).fillna(0).to_numpy()
    ref = pd.read_csv(fast.HERE / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].reindex(days); c = np.corrcoef(base[ref.notna()], ref.dropna())[0, 1]; print("the bot rebuilt bet by bet: correlation with bot_daily.csv.gz", round(c, 4), "| Sharpe", fast.sh(pd.Series(base)), "against", fast.sh(ref), "| bets", len(L), L.groupby("bar").size().to_dict(), "| short", int((L.way < 0).sum())); assert c > .99
    px = fast.panel("1h"); H = K.extra(); S = {m: K.signal(m, px, H) for m in ("all_panic", "excited", "small")}; at = L["at"].dt.floor("h") - pd.Timedelta("1h")
    def state(m): s = S[m].stack(); return s.reindex(pd.MultiIndex.from_arrays([at, L.coin.str[:-3]])).fillna(0).to_numpy()
    P = S["all_panic"].max(axis=1).reindex(at).fillna(0).to_numpy(); C = {"31 panic": (P > 0) & (L.way < 0), "32 excited": (state("excited") > 0) & (L.way < 0), "33 small": state("small") == -L.way}; yr = days.year.to_numpy(); rng = np.random.default_rng(1); out = {}
    def gain(y): z = y * (base.std() / y.std()); return z - base
    tv = lambda d: float(d.mean() / d.std() * len(d) ** .5); group = L.bar + (L.way > 0).astype(str) + L["at"].dt.year.astype(str); size = np.asarray(X.sum(axis=1)).ravel()
    for nm, cut in C.items():
        cut = np.asarray(cut); y = base - np.asarray(X[cut].sum(axis=0)).ravel(); d = gain(y); B = []
        pools = [(np.flatnonzero(group == u), int((cut & (group == u)).sum())) for u in group[cut].unique()]
        for _ in range(1000): j = np.concatenate([rng.choice(p, m, replace=False) for p, m in pools]); B.append(gain(base - np.asarray(X[j].sum(axis=0)).ravel()).mean())
        by = {int(a): round(fast.sh(pd.Series(y[yr == a])) - fast.sh(pd.Series(base[yr == a])), 2) for a in np.unique(yr)}; win = size[cut]
        out[nm] = {"bets left out": int(cut.sum()), "by bar": L[cut].groupby("bar").size().to_dict(), "of them won, of 100": round(100 * float((win > 0).mean()), 1), "all bets of the same kinds won, of 100": round(100 * float((size[np.concatenate([p for p, _ in pools])] > 0).mean()), 1), "what they earned, % of the account": round(100 * float(win.sum()), 2), "Sharpe": [fast.sh(pd.Series(base)), fast.sh(pd.Series(y))], "t of the difference": round(tv(d), 2), "Sharpe gained by year": by, "random as good, of 100": round(100 * float((np.array(B) >= d.mean()).mean()), 1)}
        o = out[nm]; o["PASSES"] = o["t of the difference"] >= 3.3 and sum(v > 0 for v in by.values()) >= 3 and o["random as good, of 100"] < 5 and o["bets left out"] >= 100; print(nm, o)
    (K.HERE / "bot_bets.json").write_text(json.dumps(out, indent=1) + "\n")
