"""Dig 2, twentieth look: shared falls bought within the hour.   VENV_PYTHON calm/curve.py events|curve|mark|broke|two|worst   -> calm/tables/curve_*.csv
Written before looking (asked by the study session, 13:15 Paris of its clock). A curve, not a rule.
LINE: a coin, agitated at the last closed hour (look1.py's limits), whose 24-hour move goes under minus one usual day (middle |daily move| of its 30 days before midnight). SHARE = coins under their line / coins with data, every minute.
FALL, counted once: the first minute at which the share reaches a level (one coin; a tenth; a third; two thirds) with no minute at that level in the 24 hours before. Bought: the coins under their line at that minute, equal parts (known then); beside, the average of all coins.
DELAY after that minute: 1, 15 min, 1, 2, 4, 8, 24 h. Gain (a) to a FIXED end, 24 h after the line: what waiting loses; (b) kept 24 h from its own buy. bps before costs, one fall one vote, errors from weeks. 2018-21: Binance spot minutes; 2022-26: Binance perpetual minutes; by year. The levels are nested: not four proofs. 4 levels x 7 delays x 2 = 56 cells a period.
MARK: the same falls at a third or more from 2022-03-22, same coins, bought at Kraken Futures' mark price one minute, 15 min, 1 h, 4 h after, against Binance on the same falls.
BROKE: 2026 beside the other years, at a third: number of falls, size at the line, what follows in 24 and 72 h, how much lower it first goes, bitcoin's part (its 24-hour move less the coins'), the coins' 30 days before, hour and weekday. With 2026's count: how often would as few falls drawn from 2022-25 do as badly (2,000 draws)?
TWO: by coin's cheapness (cost in and out over its usual day, that year): the cheapest third of the coins bought against the rest: net bps a dollar (true cost by coin and year, 24 h of funding for a long) and % of an account traded a day when each fall gets one whole account.
WORST: each fall at a third, bought after 1 h, the account whole in it: the lowest point within 24 h and 10 days, the loss when held to its END (the bought coins' 24-hour move is back over 0, or 10 days). The five worst, by date.
EXPECTED: most of the gain in the first 4 hours since 2022, more at two thirds; 2026 fewer falls, that go on; the worst about -30 %.
Why this can't leak: line, state and usual day use closed minutes, hours and days; the coins bought are those known at that minute; buys at a later minute's close."""
import sys, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from pathlib import Path
import look1 as L, fast, hind as Hh
from look1 import T, HERE, YS
from look4 import save
G = {"2018-21": (pd.Timestamp("2017-08-01"), pd.Timestamp("2022-01-01"), "2018-09"), "2022-26": (pd.Timestamp("2021-12-01"), pd.Timestamp("2026-09-01"), "2022-01-31")}; LV = {"one coin": 1e-9, "a tenth": .1, "a third": 1 / 3, "two thirds": 2 / 3}; DL = {"1 min": 1, "15 min": 15, "1 h": 60, "2 h": 120, "4 h": 240, "8 h": 480, "24 h": 1440}; CA = Path.home() / "perp_1m/events"
def minutes(g):
    a, z, _ = G[g]; n = int((z - a) / pd.Timedelta("1min")); o = {}
    if g == "2022-26": import min1, bars; o = {c: min1.load(c) for c in bars.coins()}
    else:
        import minutes as Mi
        for c in fast.COINS:
            if not (Mi.DIR / "spot" / f"{c}.npz").exists(): continue
            t0, d = Mi.load(c, "spot", ("close",)); v = np.full(n, np.nan, "float32"); s = int((t0 - a) / pd.Timedelta("1min")); x = d["close"].astype("float32"); lo = max(s, 0); hi = min(n, s + len(x))
            if hi > lo: v[lo:hi] = x[lo - s:hi - s]; o[c] = v
    c = list(o); P = np.stack([pd.Series(o[k]).ffill(limit=60).to_numpy("float32") for k in c], 1); return a, c, P
def states(g):
    a, c, P = minutes(g); nh = len(P) // 60; H = pd.DataFrame(P[59::60][:nh], pd.date_range(a, periods=nh, freq="h"), c).astype(float); ab = H.pct_change(fill_method=None).abs(); q = ab.rolling(24, min_periods=20).mean() / ab.rolling(720, min_periods=600).mean(); ag = q.gt(L.limits(q, .8), axis=0) & q.notna(); D = H[H.index.hour == 23]; us = D.pct_change(fill_method=None).abs().rolling(30, min_periods=20).median(); return a, c, P, H, q, ag, us
def events():
    CA.parent.mkdir(exist_ok=True); out = {}
    for g in G:
        a, c, P, H, q, ag, us = states(g); T_ = len(P); hr = np.arange(T_) // 60; A = np.zeros_like(P, bool); lag = hr - 1; ok = lag >= 0; A[ok] = ag.to_numpy()[lag[ok]]; Qk = np.zeros_like(P, bool); Qk[ok] = q.notna().to_numpy()[lag[ok]]; dy = np.arange(T_) // 1440 - 1; U = np.full_like(P, np.nan); o2 = dy >= 0; U[o2] = us.to_numpy("float32")[np.minimum(dy[o2], len(us) - 1)]     # the state of the last closed hour, the usual day of the last closed day
        mv = np.full_like(P, np.nan); mv[1440:] = P[1440:] / P[:-1440] - 1; under = A & (mv < -U); live = Qk & np.isfinite(mv) & np.isfinite(U); sh = under.sum(1) / np.maximum(live.sum(1), 1); sh[live.sum(1) < 8] = 0; f0 = int((pd.Timestamp(G[g][2]) - a) / pd.Timedelta("1min")); R = []
        for l, v in LV.items():
            on = np.flatnonzero(sh >= v); on = on[on >= 1440]; new = on[np.r_[True, np.diff(on) > 1440]]
            for i in new[(new >= f0) & (new < T_ - 11 * 1440)]: R.append((l, int(i), a + pd.Timedelta(minutes=int(i) + 1), np.flatnonzero(under[i]).tolist(), float(np.nanmean(mv[i][under[i]])), float(np.nanmean((mv[i] / U[i])[under[i]])), float(np.nanmean(mv[i][live[i]])), float(mv[i][c.index("BTC")]) if "BTC" in c else np.nan))
        out[g] = pd.DataFrame(R, columns=["level", "i", "known", "coins", "move", "in usual days", "market", "btc"]); print(g, out[g].level.value_counts().to_dict())
    pd.to_pickle(out, CA.with_suffix(".pkl"))
def ev(v, t):
    v = pd.Series(np.asarray(v, float), t).dropna()
    if len(v) < 6: return ""
    u, e = Hh.ratio(v, pd.Series(1., v.index), v.index.to_period("W")); return f"{u:.0f} ({u / e:+.1f})"
def path(P, i, cs, d, e): return float(np.nanmean(P[i + e, cs] / P[i + d, cs] - 1)) * 1e4
def curve():
    E = pd.read_pickle(CA.with_suffix(".pkl")); R = []
    for g in G:
        a, c, P = minutes(g); allc = np.arange(len(c))
        for l in LV:
            e = E[g][E[g].level == l]; t = pd.DatetimeIndex(e.known)
            for n, d in DL.items():
                own = np.array([path(P, i, cs, d, d + 1440) for i, cs in zip(e.i, e.coins)]); fix = np.array([path(P, i, cs, d, 1441) for i, cs in zip(e.i, e.coins)]) if d < 1440 else own * np.nan; mk = np.array([path(P, i, allc, d, d + 1440) for i in e.i]); R.append({"years": g, "share of coins": l, "falls": len(e), "bought after": n, "to 24 h after the line": ev(fix, t), "kept 24 h": ev(own, t), "all coins, kept 24 h": ev(mk, t), "up, of 100": round(100 * float((own > 0).mean())), **{str(y): (round(float(np.nanmean(own[t.year == y]))) if (t.year == y).sum() > 2 and np.isfinite(own[t.year == y]).any() else None) for y in range(2018, 2027) if (t.year == y).any()}})
    save(R, "curve")
def mark():
    import urllib.request, time; from concurrent.futures import ThreadPoolExecutor
    E = pd.read_pickle(CA.with_suffix(".pkl"))["2022-26"]; E = E[(E.level == "a third") & (E.known >= "2022-03-23")]; a, c, P = minutes("2022-26"); f = CA.with_name("mark.pkl"); K = pd.read_pickle(f) if f.exists() else {}
    def get(j):
        i, k = j; s = int((a + pd.Timedelta(minutes=i)).timestamp()); sym = {"BTC": "XBT"}.get(c[k], c[k]); r = {}
        for lo in (s, s + 1700 * 60):
            u = f"https://futures.kraken.com/api/charts/v1/mark/PF_{sym}USD/1m?from={lo}&to={lo + 1699 * 60 if lo == s else s + 1740 * 60}"
            for n in range(5):
                try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=40)); r |= {(x["time"] // 1000 - s) // 60: float(x["close"]) for x in d.get("candles", [])}; break
                except Exception: time.sleep(1.5 ** n)
        return j, r
    todo = [(int(i), int(k)) for i, cs in zip(E.i, E.coins) for k in cs if (int(i), int(k)) not in K]
    with ThreadPoolExecutor(10) as ex: K |= dict(ex.map(get, todo))
    pd.to_pickle(K, f); R = []
    for n, d in {"1 min": 1, "15 min": 15, "1 h": 60, "4 h": 240}.items():
        k_, b_, t = [], [], []
        for i, cs, w in zip(E.i, E.coins, E.known):
            v = [(K[i, k][d + 1440] / K[i, k][d] - 1, P[i + d + 1440, k] / P[i + d, k] - 1) for k in cs if d in K.get((i, k), {}) and d + 1440 in K[i, k]]
            if v: x = np.nanmean(np.array(v), 0) * 1e4; k_.append(x[0]); b_.append(x[1]); t.append(w)
        t = pd.DatetimeIndex(t); R.append({"bought after": n, "falls": len(t), "Kraken's mark, kept 24 h": ev(k_, t), "Binance, same falls and coins": ev(b_, t), "difference": round(float(np.mean(k_) - np.mean(b_)), 1), **{str(y): round(float(np.array(k_)[t.year == y].mean())) for y in YS if (t.year == y).sum() > 2}})
    save(R, "curve_mark")
def table():
    E = pd.read_pickle(CA.with_suffix(".pkl")); O = []
    for g in G:
        a, c, P, H, q, ag, us = states(g); am = P / P[0]; K = L.cost(); e = E[g][E[g].level == "a third"].copy(); usd = us.to_numpy()
        for _, x in e.iterrows():
            i, cs = x.i, x.coins; s = P[i + 60:i + 60 + 14400, cs] / P[i + 60, cs]; m = np.nanmean(s, 1); b24 = np.nanmean(P[i + 60 - 1440 + np.arange(14400)][:, cs], 1) if False else None; back = np.nanmean(P[i + 60:i + 60 + 14400, cs] / P[i + 60 - 1440:i + 60 - 1440 + 14400, cs] - 1, 1); j = np.flatnonzero(back > 0); j = int(j[0]) if len(j) else 14399; d30 = float(np.nanmean(P[i] / P[max(i - 43200, 0)] - 1)); y = x.known.year; co = np.array([2 * K.loc[c[k], y] if y >= 2022 and c[k] in K.index else 19. for k in cs]); u = np.array([1e4 * usd[i // 1440 - 1, k] for k in cs]); r1 = 1e4 * (P[i + 1500, cs] / P[i + 60, cs] - 1)
            O.append({"years": g, "known": x.known, "coins": len(cs), "move %": 100 * x.move, "usual days": x["in usual days"], "btc less coins %": 100 * (x.btc - x.market), "coins' 30 days %": 100 * d30, "24 h": 1e4 * (m[1440] - 1), "72 h": 1e4 * (m[4320] - 1), "lowest 24 h": 1e4 * (np.nanmin(m[:1441]) - 1), "lowest 10 d": 1e4 * (np.nanmin(m) - 1), "to its end": 1e4 * (m[j] - 1), "days to its end": j / 1440, "ratio": co / u, "r1": r1, "co": co})
    return pd.DataFrame(O)
def broke():
    O = table(); O.drop(columns=["ratio", "r1", "co"]).round(2).to_csv(T / "curve_falls.csv", index=False); O["y"] = O.known.dt.year; A = O.groupby("y"); R = A.agg(falls=("24 h", "size"), move=("move %", "mean"), usual=("usual days", "mean"), btc=("btc less coins %", "mean"), before=("coins' 30 days %", "mean"), h24=("24 h", "mean"), mid24=("24 h", "median"), up24=("24 h", lambda v: 100 * (v > 0).mean()), h72=("72 h", "mean"), low24=("lowest 24 h", "mean"), days=("days to its end", "median")).round(1).reset_index(); save(R.to_dict("records"), "curve_broke"); x, w = O[O.y.between(2022, 2025)]["24 h"].to_numpy(), O[O.y == 2026]["24 h"].to_numpy(); rng = np.random.default_rng(0); print("2026:", len(w), "falls, mean", round(w.mean()), "| as few from 2022-25 as bad:", round(100 * np.mean([rng.choice(x, len(w)).mean() <= w.mean() for _ in range(2000)]), 1), "of 100")
    n = O[O.y >= 2022]; print("links with the next 24 h, 2018-21 then 2022-26:", {k: [round(float(z[k].corr(z["24 h"], method="spearman")), 2) for z in (O[O.y < 2022], n)] for k in ("move %", "usual days", "coins", "btc less coins %", "coins' 30 days %")}, "falls", len(O) - len(n), len(n)); print("2026's falls"); print(O[O.y == 2026].drop(columns=["ratio", "r1", "co", "years", "y"]).round(1).to_string())
def two():
    O = table(); R = []
    for g in G:
        o = O[O.years == g]; yrs = (o.known.max() - o.known.min()).days; pool = np.concatenate(o.ratio.to_list()); lim = np.nanquantile(pool, 1 / 3)
        for n, f in (("all coins bought", lambda r: np.isfinite(r)), ("cheapest third for their moves", lambda r: r <= lim), ("the others", lambda r: r > lim)):
            v = [(np.nanmean((r1 - co - 2.4)[f(ra)]), np.nanmean(r1[f(ra)]), k) for ra, r1, co, k in zip(o.ratio, o.r1, o.co, o.known) if f(ra).any()]; t = pd.DatetimeIndex([x[2] for x in v]); net = np.array([x[0] for x in v]); R.append({"years": g, "coins": n, "falls": len(v), "before costs": ev([x[1] for x in v], t), "net a fall": ev(net, t), "net bps a dollar traded": round(net.mean() / 2, 1), "traded a day, % of the account": round(200 * len(v) / yrs, 1), "gain a day, bps": round(net.sum() / yrs, 2), **{str(y): round(net[t.year == y].mean()) for y in sorted(set(t.year))}})
    save(R, "curve_two")
def worst():
    O = table(); R = []
    for g in G: o = O[O.years == g]; R.append({"years": g, "falls": len(o), **{f"{k}: middle, worst 1 in 10, worst (%)": " / ".join(f"{x / 100:.1f}" for x in (o[k].median(), o[k].quantile(.1), o[k].min())) for k in ("lowest 24 h", "lowest 10 d", "24 h", "to its end")}, "mean to its end, bps": ev(o["to its end"], pd.DatetimeIndex(o.known))})
    save(R, "curve_worst"); print(O.sort_values("to its end").head(8).drop(columns=["ratio", "r1", "co"]).round(1).to_string())
if __name__ == "__main__": pd.set_option("display.width", 280); pd.set_option("display.max_columns", 40); globals()[sys.argv[1]]()
