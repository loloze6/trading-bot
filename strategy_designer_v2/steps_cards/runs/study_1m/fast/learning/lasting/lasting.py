"""Dig 16, `lasting`: the learning model taught from the price 5 MINUTES after the signal: what is left that can still be had?   (BRIEFS.md, dig 16; the study session, 2026-12-24)
  VENV_PYTHON lasting.py fetch past|time|later [seconds]    price 5 minutes after each hour, Binance spot (resumes)      VENV_PYTHON lasting.py fetch mark      Kraken Futures' mark price at the same moment, 2022-03 on
  PROOF, inside `past`: the same code taught from the signal's own price must give the candidate's sayings back, or nothing is written
  VENV_PYTHON lasting.py past        the 3 variants and the references, to 2021 -> tables/past.json, past.md      VENV_PYTHON lasting.py time      the variants that passed, on the coins most traded at the time, dead ones in
  VENV_PYTHON lasting.py later       ONLY the variants that passed `past`: 2022-01 to 2026-08, NOT BLIND -> tables/later.json, later.md
RULES, written 2026-12-24 before any figure of this dig
- THE SAME: 40 signals, trees, settings, a new model every 3 months, all hours before it, one trading rule (in past 19 bps of expected gain, out when its way changes): walk.py, untouched.
- THE ONE CHANGE: the outcome taught, and said, runs from the average price of the 5th minute after the signal's close to the same moment 4, 12, 24 hours later. **3 variants.** An hour without a trade in that minute teaches nothing.
- FILLED at that same price (5th minute). An hour without it: the position waits. "One hour late" = the 5th minute of the next hour.
- REFERENCES, not variants, never to be chosen: the candidate (taught from the close, 4 hours) and its sisters of 12 and 24 hours, filled at the same 5th minute: what the change of target itself brings.
- COST: to 2021 9.5 bps a side, and beside it each coin's own of 2022 (spread/by_coin.csv, the dearest year known). From 2022 each coin's own cost of that year. Funding as in fast.py.
- TO 2021, a variant PASSES if, at the 5th minute, 9.5 bps: t at least 2.9, above 0 one hour late, above 0 in 3 of the 4 years (walk.py's mark, at this fill). Not passed: not read later. On Kraken spot's first trade after the signal: shown beside, decides nothing.
- FROM 2022, NOT BLIND: these years were read with this model once, then by state and by cost. Two prices, as at the final reading: Kraken Futures' mark (5 minutes after; where the bot trades; from 2022-03) and Binance's 5th minute.
  THE MARK (the brief's): +0.2 of Sharpe beside the bot by size/mix.py's rule, the variant's own past days to 2021 giving its usual swing; AND 2025-26 together above 0 after costs. On BOTH prices. A pass = a candidate for days to come only.
- SHARES of the signals: gain in the trees of the way's model, each quarter's model, averaged by year.
- TWO FACTORS: net bps a dollar traded; dollars traded a day, of the account.
EXPECTED, the owner, before: to 2021 the 4-hour one a little better at this fill than the candidate's 2.96 (3.0 to 3.2), 12 hours 1.5 to 2.5, 24 hours under 1 and failing; money turned over a third to a half lower at 12 hours. The signals of the last hour (move1, bar close, bar range)
lose weight, moves of a day and the market's gain some. From 2022: 0.3 to 0.8 alone on the coins' own costs, 2025-26 around 0 or under; beside the bot +0.05 to +0.15: the mark FAILS. Why: to 2021 already the 5 minutes took a fifth only; what died after 2024 is not the first minute.
Why this can't leak: signals from the close and before; the outcome taught begins 5 minutes after it and ends at least one horizon before the first day said (walk.py's gap of twice the horizon); fills are after the decision; no file after 2026-08-31 is asked for."""
import io, json, sys, time, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import get_context
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parents[1])]
import numpy as np, pandas as pd
import walk as W, fast, signals as S, fetch_hours as F, figures as G
D = S.CACHE / "minute5"; T = HERE / "tables"; LAST = pd.Timestamp("2026-08-31 23:00"); H = (4, 12, 24); HF = "hours_final"; MARK = S.CACHE / "mark5.pkl"
def one(a):
    c, m, stop = a; f = D / f"{c}-{m}.pkl"
    if f.exists() or time.time() > stop: return f.exists()
    try: b = F.fb.get(f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/1m/{c}USDT-1m-{m}.zip")
    except Exception as x:
        if "404" not in str(x): raise
        pd.Series(dtype=float).to_pickle(f); return True
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 5, 7]).apply(pd.to_numeric, errors="coerce").dropna(); ms = d[0].where(d[0] < 1e14, d[0] // 1000); t = pd.to_datetime(ms.astype("int64"), unit="ms").dt.floor("min"); assert t.max() <= LAST + pd.Timedelta("1h")
    k = (t.dt.minute == 4) & (d[5] > 0); p = (d[7] / d[5])[k].set_axis(t[k].dt.floor("h")); p[~p.index.duplicated()].to_pickle(f); return True
def fetch(what, stop):
    D.mkdir(exist_ok=True); todo = []; rng = lambda a, b: [str(m) for m in pd.period_range(a, b, freq="M")]
    if what == "time":
        import at_the_time as A
        M = A.listed()
        for c in M:
            on = M.index[M[c]]
            if len(on): h = pd.read_pickle(S.CACHE / "hours" / f"{c}.pkl"); todo += [(c, m) for m in rng(on[0], h.index[-1])]
    else:
        for c in fast.COINS:
            f = S.CACHE / ("hours" if what == "past" else HF) / f"{c}.pkl"
            if f.exists(): i = pd.read_pickle(f).index; a, b = (i[0], min(i[-1], S.END)) if what == "past" else (max(i[0], pd.Timestamp("2022-01-01")), i[-1]); todo += [(c, m) for m in rng(a, b)] if a <= b else []
    with ThreadPoolExecutor(20) as ex: ok = list(ex.map(one, [(c, m, stop) for c, m in todo]))
    print(what, sum(ok), "of", len(todo), "coin-months", flush=True)
def price(cols, ix):
    """the 5th minute's price after each hour's close, stamped as that hour (its start), as figures.filled"""
    o = {}
    for c in cols: f = [pd.read_pickle(x) for x in sorted(D.glob(f"{c}-20*.pkl"))]; o[c] = pd.concat([x for x in f if len(x)]) if any(len(x) for x in f) else pd.Series(dtype=float, index=pd.DatetimeIndex([]))
    m = pd.DataFrame(o); m.index = m.index - pd.Timedelta("1h"); return m.reindex(index=ix, columns=cols)
def mark():
    def piece(a):
        c, t, n = a; s = "XBT" if c == "BTC" else c; u = f"https://futures.kraken.com/api/charts/v1/mark/PF_{s}USD/5m?from={int(t.timestamp())}&to={int(min(t + n, LAST + pd.Timedelta('59min')).timestamp()) - 1}"
        for i in range(6):
            try: d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()); break
            except Exception as x: err = x; time.sleep(2 ** i)
        else: raise err
        assert not d.get("more_candles"), a; return [(k["time"], float(k["close"])) for k in d["candles"] if k["time"] % 3600000 == 0]
    n = pd.Timedelta(minutes=5 * 1990); O = {}
    with ThreadPoolExecutor(12) as ex:
        for c in fast.COINS: v = [y for z in ex.map(piece, [(c, t, n) for t in pd.date_range("2022-03-01", LAST, freq=n)]) for y in z]; s = pd.Series(dict(v), dtype=float); s.index = pd.to_datetime(s.index, unit="ms"); s = s.sort_index(); s.index -= pd.Timedelta("1h"); O[c] = s; print(c, len(s), s.index[0] if len(s) else "", flush=True)
    pd.DataFrame(O).asfreq("h").to_pickle(MARK)
def part(a):
    who, h, q = a; X, b, P, t = JOBS[who]; s, w, m, names = W.walk("trees", h, X, b, P, teach=t, quarters=q); z = slice(q[0], q[-1] - pd.Timedelta("1h")); g = pd.Series(m.booster_.feature_importance("gain"), names); return who, h, q[0], s[z], w[z], g / g.sum()
def say(todo, Q, name, n=3):
    """todo: (who, h) -> {(who, h): size, way, shares by quarter}; kept on disk by name"""
    out = {}; need = []
    for k in todo: f = S.CACHE / f"lasting_{name}_{k[0]}_{k[1]}.pkl"; (out.__setitem__(k, pd.read_pickle(f)) if f.exists() else need.append(k))
    if need:
        with get_context("fork").Pool(n) as p: got = p.map(part, [(w, h, Q[i:i + 2]) for i in range(len(Q) - 1)[::-1] for w, h in need], chunksize=1)
        for k in need: g = sorted([x for x in got if x[:2] == k], key=lambda x: x[2]); ix = JOBS[k[0]][1]["close"].index; out[k] = {"size": pd.concat([x[3] for x in g]).reindex(ix), "way": pd.concat([x[4] for x in g]).reindex(ix), "shares": pd.DataFrame({x[2]: x[5] for x in g}).T}; pd.to_pickle(out[k], S.CACHE / f"lasting_{name}_{k[0]}_{k[1]}.pkl")
    return out
def position(z, b, h, who=None): return W.rule((z["size"] * z["way"] * b["s"] * h ** .5).where((b["age"] >= 2160) if who is None else who))
def own(cols, year=None):
    d = pd.read_csv(HERE.parents[1] / "spread" / "by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda x: float(str(x).split("±")[0]) if str(x).strip() not in ("", "nan") else np.nan).reindex(cols); d = d.bfill(axis=1).ffill(axis=1).fillna(d.max()); return d
def days(pos, C, cost, a=None, late=0, n=None):
    """daily gain after costs, before, costs, dollars traded, of the account; cost: a number (bps) or own()'s table"""
    px = {"close": C.asfreq("h"), "bar": "1h", "from": a, "read": "-"}; h, r, g, c, f, t, live = fast.run(pos, px, late, 1.0); live = live if n is None else n.reindex(g.index).replace(0, np.nan)
    if isinstance(cost, pd.DataFrame): k = np.stack([cost[str(min(max(y, 2022), 2026))].reindex(t.columns).to_numpy() for y in t.index.year]) if a else cost["2022"].reindex(t.columns).to_numpy(); c = t * k * 1e-4
    else: c = t * cost * 1e-4
    s = lambda x: x.sum(axis=1).div(live).fillna(0).resample("D").sum(); o = pd.DataFrame({"net": s(g - c - f), "gross": s(g), "cost": s(c), "fund": s(f), "traded": s(t)}); on = s(h.abs()) > 0; return o[on.idxmax():]
def line(d, l=None):
    x = d.net; o = {"sharpe": fast.sh(x), "t": round(float(x.mean() / x.std() * len(x) ** .5), 1), "net bps a dollar traded": round(1e4 * float(x.sum() / d.traded.sum()), 1), "before costs": round(1e4 * float(d.gross.sum() / d.traded.sum()), 1), "traded a day, of the account": round(float(d.traded.mean()), 2), "by year": {int(y): fast.sh(v) for y, v in x.groupby(x.index.year)}}
    return o | ({"one hour late": fast.sh(l.net)} if l is not None else {})
def left(z, b, h, P, use=None):
    """how well what is said is found again from the 5th minute on, over 4, 12, 24 hours: link of the expected gain (in usual moves) with the move, and bps on the tenth it expects most of"""
    e = (z["size"] * z["way"]).where(b["age"] >= 2160); g = e * b["s"] * h ** .5; L = np.log(P); o = {}
    for k in H: r = L.shift(-k) - L; v = pd.DataFrame({"e": e.stack(future_stack=True), "g": g.stack(future_stack=True), "r": (r / (b["s"] * k ** .5)).clip(-4, 4).stack(future_stack=True), "m": r.stack(future_stack=True)}).dropna(); q = v[v.g.abs() >= v.g.abs().quantile(.9)]; o[f"{k} h"] = [round(float(v.e.corr(v.r)), 4), round(1e4 * float((np.sign(q.g) * q.m).mean()), 1)]
    return o
def groups(s):
    """shares by family, by year"""
    fam = lambda n: "the last 1-2 hours" if n in ("move1", "move2", "size of move1", "bar range", "bar close", "volume1", "takers1") else "4 to 24 hours" if n in ("move4", "move8", "move24", "size of move24", "swing6", "swing24", "place24", "volume24", "takers24") else "3 to 30 days" if n in ("move72", "move168", "move720", "swing168", "swing level", "place168", "place720", "trade size") else "the market" if n.startswith(("BTC", "all")) else "against the others" if n.startswith("against") else "the calendar"
    y = s.groupby(s.index.year).mean(); return {"families, of 100": (100 * y.T.groupby(fam).sum()).round().astype(int).to_dict(), "first ten": {k: round(100 * float(v), 1) for k, v in s.mean().nlargest(10).items()}}
def show(R, f):
    q = "| | Sharpe (t) | one hour late | net bps a dollar | before costs | dollars traded a day | by year | own costs |\n|" + "---|" * 8 + "\n" + "\n".join(f"| {k} | {v['sharpe']} ({v['t']}) | {v.get('one hour late')} | {v['net bps a dollar traded']} | {v['before costs']} | {v['traded a day, of the account']} | {' '.join(str(x) for x in v['by year'].values())} | {v.get('own costs', '')} |" for k, v in R.items() if isinstance(v, dict) and "sharpe" in v); f.write_text(q + "\n"); print(q, flush=True)
def past():
    global JOBS
    X, b = S.build(fast.COINS); C = b["close"]; P5 = price(list(C), C.index).where(C.notna()); JOBS = {"minute5": (X, b, P5, None), "close": (X, b, C, None)}; cov = round(100 * float(P5.notna().sum().sum() / C.notna().sum().sum()), 2); print("hours with a price in the 5th minute, of 100:", cov, flush=True)
    Z = say([("minute5", h) for h in H] + [("close", h) for h in H], W.Q, "past"); old = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); gap = max(float((Z["close", 4][k] - old[k]).abs().max().max()) for k in ("size", "way")); assert gap < 1e-5 and Z["close", 4]["way"].notna().sum().sum() == old["way"].notna().sum().sum(), gap; print("PROOF: taught from the close, the candidate's sayings come back; largest gap", gap, flush=True)
    at = P5.where(b["age"] >= 2160)["2018-04-01":]; K = G.first_trade(fast.panel("1h"))["2018-04-01":]; R = {"hours with the price, of 100": cov}; daily = {}
    for (w, h), z in Z.items():
        p = position(z, b, h); d = days(p, at, 9.5); l = days(p, at, 9.5, late=1); n = f"{'VARIANT' if w == 'minute5' else 'reference'} {h} h, taught from {'the 5th minute' if w == 'minute5' else 'the close'}"; daily[n] = d.net
        R[n] = line(d, l) | {"own costs": fast.sh(days(p, at, own(list(at))).net), "Kraken spot, first trade after": fast.sh(days(p, K, 9.5).net), "left from the 5th minute: link, bps on the first tenth": left(z, b, h, P5)} | groups(z["shares"]); v = R[n]; v["PASSES"] = bool(w == "minute5" and v["t"] >= 2.9 and v["one hour late"] > 0 and sum(x > 0 for x in v["by year"].values()) >= 3)
    T.mkdir(exist_ok=True); (T / "past.json").write_text(json.dumps(R, indent=1) + "\n"); pd.DataFrame(daily).to_csv(T / "past_daily.csv.gz", float_format="%.6g"); show(R, T / "past.md"); print({k: v["PASSES"] for k, v in R.items() if isinstance(v, dict)}); print("links between the daily gains\n", pd.DataFrame(daily).corr().round(2).to_string())
def passed(): R = json.loads((T / "past.json").read_text()); return [h for h in H if R[f"VARIANT {h} h, taught from the 5th minute"]["PASSES"]]
def coins_of_the_time():
    global JOBS
    import at_the_time as A
    M = A.listed(); keep = [c for c in M if M[c].any()]; M = M[keep]; X, b = S.build(keep, among=M); P5 = price(keep, M.index).where(b["close"].notna()); JOBS = {"minute5": (X, b, P5, M.cummax()), "close": (X, b, b["close"], M.cummax())}; hs = passed(); Z = say([("minute5", h) for h in hs] + [("close", 4)], W.Q, "time"); n = M.sum(axis=1); R = {}; last = b["close"].apply(lambda x: x.last_valid_index()); dead = [c for c in keep if last[c] < pd.Timestamp("2021-12-01")]
    for (w, h), z in Z.items(): p = position(z, b, h, M); d, l = (days(p, P5["2018-04-01":], 9.5, late=i, n=n) for i in (0, 1)); R[f"{'VARIANT' if w == 'minute5' else 'reference'} {h} h, coins of the time"] = line(d, l) | {"at 20 bps": fast.sh(days(p, P5["2018-04-01":], 20, n=n).net), "coins": len(keep), "left Binance by 2021-12": len(dead), "own costs": ""}
    (T / "time.json").write_text(json.dumps(R, indent=1) + "\n"); show(R, T / "time.md")
def later():
    global JOBS
    sys.path.insert(0, str(HERE.parents[1] / "size")); import mix
    hs = passed(); assert hs, "no variant passed to 2021"; X, b = S.build(fast.COINS, LAST, S.load(fast.COINS, LAST, HF)); C = b["close"]; P5 = price(list(C), C.index).where(C.notna()); JOBS = {"minute5": (X, b, P5, None), "close": (X, b, C, None)}; Q = pd.date_range("2022-01-01", "2026-10-01", freq="QS"); Z = say([("minute5", h) for h in hs] + [("close", 4)], Q, "later", 4); cost = own(fast.COINS)
    at = {"Binance, 5th minute": P5.where(b["age"] >= 2160)["2017":], "Kraken Futures, mark, 5 minutes after": pd.read_pickle(MARK)}; old = pd.read_csv(T / "past_daily.csv.gz", index_col=0, parse_dates=True); choices = json.loads(mix.CH.read_text()); R = {}; daily = {}; bot = mix.rd(mix.F / "bot_daily.csv.gz", stop="2026-08-31")
    for (w, h), z in Z.items():
        p = position(z, b, h); n0 = f"{'VARIANT' if w == 'minute5' else 'reference'} {h} h, taught from {'the 5th minute' if w == 'minute5' else 'the close'}"
        for k, pr in at.items():
            d, l = (days(p, pr, cost, "2022-01-01", i) for i in (0, 1)); x = d.net; both = {}
            for nm, SS in (("bot", {"bot": bot}), ("mix", {"bot": bot, "learning": pd.concat([old[n0].dropna(), x])})): m, _ = mix.mix(SS, choices["BOT_PARTS"], choices["SWING"], choices["MOST"]); m = m[x.index[0]:"2026-08-31"]; both[nm] = {"sharpe": fast.sh(m), "a day %": round(100 * float(m.mean()), 4), "by year": {int(y): fast.sh(v) for y, v in m.groupby(m.index.year)}}
            r = line(d, l) | {"2025-26": fast.sh(x["2025":]), "at 9.5 bps": fast.sh(days(p, pr, 9.5, "2022-01-01").net), "link with the bot": round(float(x.corr(bot.reindex(x.index))), 2), "beside the bot": both, "left from the 5th minute: link, bps on the first tenth": left({q: v["2022":] for q, v in z.items() if q != "shares"}, {q: v["2022":] for q, v in b.items()}, h, P5["2022":])} | groups(z["shares"]); r["own costs"] = f"beside the bot {both['bot']['sharpe']} -> {both['mix']['sharpe']}; 2025-26: {r['2025-26']}"; r["MARK"] = bool(w == "minute5" and both["mix"]["sharpe"] - both["bot"]["sharpe"] >= .2 and r["2025-26"] > 0); R[f"{n0} | {k}"] = r; daily[f"{n0} | {k}"] = x
    (T / "later.json").write_text(json.dumps(R, indent=1) + "\n"); pd.DataFrame(daily).to_csv(T / "later_daily.csv.gz", float_format="%.6g"); show(R, T / "later.md"); print({k: v["MARK"] for k, v in R.items()})
if __name__ == "__main__":
    w = sys.argv[1]
    if w == "fetch": mark() if sys.argv[2] == "mark" else fetch(sys.argv[2], time.time() + float((sys.argv + ["500"])[3]))
    else: {"past": past, "time": coins_of_the_time, "later": later}[w]()
