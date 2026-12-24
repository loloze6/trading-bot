"""Dig 6, follow-up (a): the hour after the US close (O1) on Kraken's own MARK, minute by minute, and the bot's bets near it.   VENV_PYTHON outside/kraken.py fetch | read -> outside/kraken.json, outside/kraken.md
Written before any of it was computed (2026-12-24). Public candles, no key, 2022-03-22 (their first day) to 2026-08-31. OBSERVED YEARS: a check of the price source, not a new proof.
fetch: mark candles of 5 minutes for our 25 coins, of 1 minute for BTC and ETH -> /root/cache/outside/mark_5m_<COIN>.pkl, mark_1m_<COIN>.pkl. Price AT a time = the open of the candle that starts then.
1 THE HOUR on the mark, Monday to Thursday, 17:00 to 18:00 New York, by year, beside Binance spot's on the same days; coins over 0.
2 MINUTE BY MINUTE: BTC and ETH, and by 5 minutes the average coin, from 16:00 to 20:00: the mean path since 16:00. Is it a jump at one minute (a fault of a price, an auction) or a slope? Late by 1, 5, 15 minutes: what is left.
3 WHAT A TIMED ORDER SAVES: a buyer who must buy between 16:00 and 20:00: price at each half hour less the price at 18:00.
4 THE BOT: its orders (delay/bot.py's own records, the net order of a coin each time it changes, 2022-01 to 2024-12: that file stops there), share of the dollars traded by UTC hour, buys and sells; sent at 17:00 New York and at 18:00; then WHAT WOULD MOVE: for each change of position at 00:00 UTC, Monday to Friday 00:00 UTC, the price at 17:00 New York before (21:00 UTC in summer, 22:00 in winter: 3 and 2 hours before) for a buy, against the price at 00:00: bps saved a dollar bought, a dollar sold waiting not at all. An upper bound: the bot decides on the close of the UTC day, so to buy earlier it would have to know its decision 2 to 3 hours before.
GUESS: the same size on the mark within 1 bp; a slope of an hour, not a minute; the bot trades at 00:00 UTC, after the hour, so nothing to win without deciding earlier.
Why this can't leak: a fixed hour of the clock; prices at their own time."""
import json, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import fetch as F
from pathlib import Path
HERE = Path(__file__).resolve().parent; A, Z = (int(pd.Timestamp(t).timestamp()) for t in ("2022-03-22", "2026-09-01"))
def one(a):
    c, r, t = a; n = {"5m": 300, "1m": 60}[r] * 1990; b = F.get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{ {'BTC': 'XBT'}.get(c, c)}USD/{r}?from={t}&to={min(t + n, Z) - 1}", 1); return [(q["time"], float(q["open"])) for q in json.loads(b)["candles"]] if b else []
def fetch():
    w = time.time()
    for r, cs in (("5m", F.COINS), ("1m", ["BTC", "ETH"])):
        for c in cs:
            f = F.D / f"mark_{r}_{c}.pkl"
            if f.exists(): continue
            n = {"5m": 300, "1m": 60}[r] * 1990
            with ThreadPoolExecutor(12) as ex: x = [q for l in ex.map(one, [(c, r, t) for t in range(A, Z, n)]) for q in l]
            s = pd.Series(dict(x)).sort_index(); s.index = pd.to_datetime(s.index, unit="ms"); s = s[:F.END]; s.to_pickle(f); print(r, c, len(s), s.index[0], round((time.time() - w) / 60, 1), "min", flush=True)
def orders():
    """the bot's net orders from delay's records: coin, minute, size"""
    f = F.D / "bot_orders.pkl"
    if f.exists(): return pd.read_pickle(f)
    import os; from concurrent.futures import ProcessPoolExecutor
    os.environ.setdefault("DELAY_CACHE", "/root/cache/outside/delay"); mine = sys.modules.pop("fetch"); sys.path.insert(0, str(HERE.parent / "delay")); import bot as B; names = sorted({n for w in json.loads(B.WF.read_text()).values() for n in w["weights"]})
    with ProcessPoolExecutor(3) as ex: S = list(ex.map(B.one, names, chunksize=2))
    by = {}
    for _, _, o in S:
        for c, v in o.items(): by.setdefault(c, []).append(v)
    x = pd.concat([pd.DataFrame({"t": B.F.START + pd.to_timedelta(m, unit="min"), "o": np.diff(np.r_[0, q]), "coin": c}) for c, v in by.items() for m, q in [B.net(v)]]); x = x[x.o.abs() > 1e-9]; x.to_pickle(f); return x
def stat(v): v = v.dropna(); return [round(float(v.mean()), 1), round(float(v.mean() / (v.std() / len(v) ** .5)), 1), len(v)]
def read():
    X = orders(); M5 = {c: pd.read_pickle(F.D / f"mark_5m_{c}.pkl") for c in F.COINS}; S = pd.read_pickle(F.D / "coins.pkl"); days = pd.date_range("2022-03-23", "2026-08-31"); wk = days[days.dayofweek < 4]; at = lambda d, h: pd.DatetimeIndex((d + pd.to_timedelta(h * 60, unit="min")).tz_localize(F.NY).tz_convert("UTC").tz_localize(None)); g = lambda v: f"{v[0]:+.1f} ({v[1]:+.1f})"; O = {}; YS = (2022, 2023, 2024, 2025, 2026)
    a, b = at(wk, 17), at(wk, 18); mk = pd.DataFrame({c: 1e4 * (s.reindex(b).to_numpy() / s.reindex(a).to_numpy() - 1) for c, s in M5.items()}, wk); sp = pd.DataFrame({c: 1e4 * (S[c].reindex(b).to_numpy() / S[c].reindex(a).to_numpy() - 1) for c in F.COINS}, wk); both = mk.notna() & sp.notna(); m, s = mk.where(both).mean(axis=1), sp.where(both).mean(axis=1)
    O["1"] = {n: {**{str(y): stat(v[v.index.year == y]) for y in YS}, "all": stat(v)} for n, v in (("Kraken's mark", m), ("Binance spot, same coins and days", s), ("the difference", m - s), ("Kraken's mark, all coins it has", mk.mean(axis=1)))}; O["1 coins over 0 on the mark"] = f"{int((mk.mean() > 0).sum())} of {mk.shape[1]}"
    T = "Observed, 2022-03-23 to 2026-08: proves nothing alone. Monday to Thursday, 17:00 to 18:00 New York, bps (errors).\n\n| | " + " | ".join([*map(str, YS), "all"]) + " |\n|" + "---|" * 7 + "\n" + "\n".join(f"| {n} | " + " | ".join(g(v) for v in o.values()) + " |" for n, o in O["1"].items()) + f"\n\nCoins over 0 on the mark: {O['1 coins over 0 on the mark']}\n"
    base = {c: s5.reindex(at(wk, 16)).to_numpy() for c, s5 in M5.items()}; path = {f"{int(h)}:{int(round((h % 1) * 60)):02d}": np.nanmean([1e4 * (s5.reindex(at(wk, h)).to_numpy() / base[c] - 1) for c, s5 in M5.items()], axis=0) for h in np.arange(16, 20.01, 1 / 6)}; O["2 path since 16:00, average coin"] = {k: round(float(np.nanmean(v)), 1) for k, v in path.items()}; T += "\n**Mean path since 16:00, average coin, bps, every 10 minutes**\n\n" + ", ".join(f"{k} {v:+.1f}" for k, v in O["2 path since 16:00, average coin"].items()) + "\n"
    O["2 minutes"] = {}
    for c in ("BTC", "ETH"):
        z = pd.read_pickle(F.D / f"mark_1m_{c}.pkl"); q = {k: z.reindex(at(wk, 17 + k / 60)).to_numpy() for k in range(0, 61)}; mv = pd.Series({k: 1e4 * np.nanmean(q[k + 1] / q[k] - 1) for k in range(60)}); top = mv.sort_values(ascending=False)[:5].round(2).to_dict(); O["2 minutes"][c] = {"whole hour": stat(pd.Series(1e4 * (q[60] / q[0] - 1))), "started late by 1, 5, 15, 30 minutes": [stat(pd.Series(1e4 * (q[60] / q[k] - 1)))[0] for k in (1, 5, 15, 30)], "largest minutes": top, "minutes over 0, of 60": int((mv > 0).sum()), "by quarter of an hour": [round(float(mv[i:i + 14].sum()), 1) for i in (0, 15, 30, 45)]}
    T += f"\n**By the minute**: {O['2 minutes']}\n"
    b18 = {c: s5.reindex(b).to_numpy() for c, s5 in M5.items()}; O["3 dearer at 18:00 than at"] = {f"{h:g}": stat(pd.Series(np.nanmean([1e4 * (b18[c] / s5.reindex(at(wk, h)).to_numpy() - 1) for c, s5 in M5.items()], axis=0))) for h in np.arange(14, 21.1, .5)}; T += "\n**The price at 18:00 less the price at that hour, bps (errors)**: " + "; ".join(f"{k}: {g(v)}" for k, v in O["3 dearer at 18:00 than at"].items()) + "\n"
    X = X[X.t >= "2022-03-23"]; ny = pd.DatetimeIndex(X.t).tz_localize("UTC").tz_convert(F.NY); tot = X.o.abs().sum(); hu = X.o.abs().groupby(X.t.dt.hour).sum() / tot * 100; O["4 share of the dollars by UTC hour"] = hu.round(1).to_dict(); mt = ny.dayofweek < 4
    near = {f"sent at {h}:00 New York, Mon to Thu": [round(100 * float(X.o.abs()[mt & (ny.hour == h)].sum() / tot), 1), round(100 * float(X.o.clip(lower=0)[mt & (ny.hour == h)].sum() / tot), 1)] for h in (16, 17, 18, 19, 20)}; O["4 near the hour: share of all dollars, of which buys"] = near
    def saved(mask, h):
        """what the order would have gained at h:00 New York of the same New York evening instead of its own time, bps a dollar, sign of the order"""
        y = X[mask]; d = pd.DatetimeIndex(y.t).tz_localize("UTC").tz_convert(F.NY).normalize().tz_localize(None); tt = at(d, h); r = np.full(len(y), np.nan)
        for c, i in y.reset_index(drop=True).groupby("coin").groups.items():
            if c in M5: s5 = M5[c]; r[i] = s5.reindex(pd.DatetimeIndex(y.t.to_numpy()[i])).to_numpy() / s5.reindex(tt[i]).to_numpy() - 1
        w = y.o.to_numpy(); ok = np.isfinite(r); G = pd.Series(1e4 * w * r)[ok].groupby(np.asarray(d)[ok]).sum(); A = pd.Series(np.abs(w))[ok].groupby(np.asarray(d)[ok]).sum(); k = G.sum() / A.sum(); e = float(((G - k * A) ** 2).sum() ** .5 / A.sum()); return [round(float(k), 1), round(float(k / e), 1), int(ok.sum())]
    mid = np.asarray(X.t.dt.hour == 0) & np.asarray(ny.dayofweek < 4); buy = (X.o > 0).to_numpy(); O["4 what another hour would give, bps a dollar"] = {"buys of 00:00 UTC put at 17:00 New York (an upper bound: decided 2 to 3 hours early)": saved(mid & buy, 17), "sells of 00:00 UTC put at 17:00": saved(mid & ~buy, 17), "buys sent at 18:00 New York put at 17:00": saved(np.asarray(mt & (ny.hour == 18)) & buy, 17), "sells sent at 17:00 New York put at 18:00": saved(np.asarray(mt & (ny.hour == 17)) & ~buy, 18), "buys sent at 17:00 put at 18:00 (waiting costs)": saved(np.asarray(mt & (ny.hour == 17)) & buy, 18)}
    T += f"\n**The bot's orders, 2022-03 to 2024-12.** Share of the dollars by UTC hour: {O['4 share of the dollars by UTC hour']}\n\nNear the hour, share of all dollars, of which buys: {near}\n\nAnother hour, bps a dollar (errors, orders): {O['4 what another hour would give, bps a dollar']}\n"; (HERE / "kraken.json").write_text(json.dumps(O, indent=1, default=float) + "\n"); (HERE / "kraken.md").write_text(T); print(T)
if __name__ == "__main__": {"fetch": fetch, "read": read}[sys.argv[1]]()
