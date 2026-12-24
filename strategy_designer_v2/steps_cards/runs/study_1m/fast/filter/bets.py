"""The bot's own bets, one by one, to 2024-12-31.   STUDY_CACHE=/root/cache/filter VENV_PYTHON filter/bets.py -> STUDY_CACHE/lines.pkl, bets.pkl (outside git); prints counts and lengths only
lines  one row a strategy held, coin and day: w (the replay's weight), gross (before costs), held (position at the close before), turn (share traded), bar, window. To 2021 the committed records on spot, from 2022 the reruns on the prices the bot trades
       (joined/): the same as fast/bot_positions*.csv.gz, before they are summed over strategies. Proof: the daily gain made from them equals bot_daily.csv.gz.
bets   a bet = a strategy on a coin from the day it goes from nothing to a position until it is back to nothing (or its 4-month window ends: the replay starts each window flat, so no bet is longer than a window).
       known: the last close whose prices a decision on its size may use: the opening day's own close for a daily strategy (it decides and trades at that close); the close BEFORE the opening day for the hourly and 4-hour ones.
       net = gain after 9.5 bps x 0.82 on what it trades and funding, over its life; size = its first position; end = its last day.
Why this can't leak: files run on: every one is cut at 2024-12-31 as it is read, no window from 2025 on is opened, nothing later is kept or shown; a bet still open on 2024-12-31 ends with its window that day anyway."""
import gzip, json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
os.environ.setdefault("STUDY_CACHE", "/root/cache/filter"); HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parent.parent)]
import numpy as np, pandas as pd
import fast, replay_days as rd
STOP = "2024-12-31"; CACHE = Path(os.environ["STUDY_CACHE"]); COST = 9.5e-4 * .82; jr, bt = rd.jr, rd.bt
def spot(k): d = rd.one(k)[1]; return k, d[d.index.get_level_values(0) <= STOP]
def lines():
    f = CACHE / "lines.pkl"
    if f.exists(): return pd.read_pickle(f)
    import joined_replay as jo
    H = {int(k): v for k, v in json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"].items()}; W = json.loads((rd.STEPS / "04_backtest/windows/research_2016.json").read_text()); H = {k: v for k, v in H.items() if W[k]["test"]["start"] <= STOP}
    with ProcessPoolExecutor(4) as ex: S = dict(ex.map(spot, sorted({h for k, v in H.items() if k < 18 for h in v}), chunksize=2))
    J = {}
    for h in {h for k, v in H.items() if k >= 18 for h in v}: d = pd.read_csv(jo.OUT / f"{jo.name(h)}.csv.gz", parse_dates=["day"]); J[h] = d[d.day <= STOP].set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); out = []
    for k, hs in H.items():
        a, z = W[k]["test"]["start"], W[k]["test"]["end"]; assert z <= STOP
        for h, v in jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls).items(): d = (S if k < 18 else J)[h]; q = d.index.get_level_values(0); out.append(d[(q >= a) & (q <= z)].fillna(0).assign(w=v, strategy=h, window=k, bar=jr.ROWS[h]["bar"]).rename_axis(["day", "coin"]).reset_index())
    x = pd.concat(out, ignore_index=True); x["coin"] = x.coin.str.removesuffix("USD"); x["gross"] = x.ret + x.turn * x.coin.map({c: bt.engine_cost(c) for c in x.coin.unique()}); x = x.rename(columns={"prev_pos": "held"}).drop(columns="ret").sort_values(["strategy", "coin", "window", "day"], ignore_index=True)
    F = fast.cs.funding(pd.date_range(x.day.min(), STOP), sorted(x.coin.unique())).stack(); fu = F.reindex(pd.MultiIndex.from_arrays([x.day, x.coin])).to_numpy(); x["fund"] = np.where(np.isnan(fu), .000237, fu); assert x.day.max() <= pd.Timestamp(STOP); x.to_pickle(f); return x
def daily(x, m=1.0): return ((x.gross - x.turn * COST - x.held * x.fund) * x.w * m).groupby([x.day, x.coin]).sum().groupby(level=0).mean()
def bets(x):
    """x gets `bet` (its number, -1: nothing open and nothing traded). Rows are sorted by strategy, coin, window, day."""
    key = x.groupby(["strategy", "coin", "window"], sort=False).ngroup().to_numpy(); held = x.held.abs().to_numpy() > 1e-9; act = held | (x.turn.to_numpy() > 1e-9); new = np.r_[True, key[1:] != key[:-1]]; begin = act & (new | ~held)      # flat at the close before, and something is traded today
    n = np.cumsum(begin) - 1; same = n >= 0; first = np.maximum.accumulate(np.where(begin, np.arange(len(x)), -1)); ok = act & same & (key == key[np.maximum(first, 0)]); x = x.assign(bet=np.where(ok, n, -1)); y = x[x.bet >= 0]; y = y.assign(net=y.gross - y.turn * COST - y.held * y.fund); g = y.groupby("bet")
    b = g.agg(strategy=("strategy", "first"), coin=("coin", "first"), window=("window", "first"), bar=("bar", "first"), w=("w", "first"), start=("day", "first"), end=("day", "last"), days=("day", "size"), net=("net", "sum")); p = y[y.held.abs() > 1e-9].groupby("bet").held; b["first_held"], b["size"] = p.first(), p.apply(lambda v: v.abs().mean())
    b["known"] = b.start - pd.to_timedelta((b.bar != "1d").astype(int), unit="D"); return x, b
if __name__ == "__main__":
    x = lines(); ref = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:STOP]; d = daily(x); j = pd.concat([d, ref], axis=1); late, old = j["2022":], j[:"2021"]; print("days", len(d), len(ref), "largest gap to bot_daily, to 2021:", float((old.iloc[:, 0] - old.iloc[:, 1]).abs().max()), "2022-24:", float((late.iloc[:, 0] - late.iloc[:, 1]).abs().max()))
    x, b = bets(x); x.to_pickle(CACHE / "lines_bets.pkl"); b.to_pickle(CACHE / "bets.pkl"); print("bets", len(b), "| never held at a midnight", int(b["size"].isna().sum()), "| by bar", b.bar.value_counts().to_dict(), "| by year", b.start.dt.year.value_counts().sort_index().to_dict()); print("days a bet lasts, by bar:"); print(b.groupby("bar").days.describe(percentiles=[.5, .9, .99]).round(1)); print("share of the daily money (weight x position) by bar", (x.w * x.held.abs()).groupby(x.bar).sum().div((x.w * x.held.abs()).sum()).round(2).to_dict())
