"""Twins, step back 4: only the first hour of the gap, on 15-minute bars.   VENV_PYTHON -W ignore twins/opening.py fetch | run | what | series | share | once
Where it comes from: first_hour.py. When a bet of break_it.py (d) opens, the coin gives back 0 bps in the first minute, 11 in 5, 27 in 15, 57 in 60 (t 9.1, each year above 0);
the 23 hours after add nothing. THE IDEA WAS FORMED ON THOSE FIGURES: on the same coins (h, i) the result is not a proof, only the money it makes. The proof is j and k,
coins those figures did not hold (j) or that the bot can trade (k).
THE RULE, written before its result (2026-12-24): decided at each hour's close. OPENING = the coin's 24-hour gap to its 5 twins is 3 usual gaps or more, and it was not, the same way,
in any of the 24 hours before. Bet against it, one size, 60 minutes (4 bars of 15 minutes), out. Nothing else.
VARIANTS, 4 (89 + 4 = 93, bar t 3.3): h) the 50 most traded with a price step of 5 bps or less, the coin alone; i) the same with its 5 twins the other way; j) ranks 51 to 100, alone;
k) the bot's 25 coins on Binance's prices, alone.
THE BAR: t 3.3 after costs, one bar late (15 minutes) above 0, 3 years of 4 above 0. A CANDIDATE only if h or i passes it AND j AND k are above 0 after costs at once and one bar late.
"One bar late" is here 15 minutes, not the hour of the earlier scripts: the study session must say whether it accepts it. An hour late there is nothing left, by construction.
Beside, not variants: double cost; usual gaps 2 and 4; holding 30 and 90 minutes; longs and shorts; without its 5 best coins and 10 best days; the bot's 25 coin by coin.
EXPECTED: h passes; j about the same; k weaker, perhaps nothing (over 24 hours the same bet lost there).
WHAT IT IS (`what`; written after h to k were read, before these; 3 x h and k = 6 more variants, 99 in all; NONE MAY REPLACE THE RULE): the coin's own 24-hour move without any
twin; five coins at random as twins; the last hour's gap instead of 24 hours. If the first two do as well, "twins" is only a name for "a coin's own large move".
A departure from the rule, found on reading the code: on the 1st of a month a case already open is counted as new. Measured by leaving out that day.
AFTER (2026-12-24, same rules, before the rerun): fast.py changed (a short is paid no funding where no rate is on file): all rerun. Rule 17 of BRIEFS.md, not a variant: m) the rule unchanged on the 25 coins
most traded at the time (same price step): Sharpe 0.5 and above 0 when 15 minutes late are asked, or the candidate falls.
Why this can't leak: lists, twins and price steps from before the month; the gap from closes to the hour; the position earns from the next quarter of an hour."""
from break_it import *
import io, zipfile
from concurrent.futures import ThreadPoolExecutor
os.environ.setdefault("STUDY_CACHE", str(CACHE)); from fetch_binance_daily import get
LAST = os.environ.get("TWINS_LAST", "2021-12")
def setup():
    C, V = data("wide"); R = renewals(C, 3, 1); st = steps(R); D, Vd = C.resample("D").last(), V.resample("D").sum(); G = {"h": {}, "j": {}, "k": {}, "m": {}}
    for T in R:
        fine = [c for c in C if st[T].get(c.split("_")[0], 9) <= 5e-4]; top = twin_lists(D[fine], Vd[fine], [T]) if len(fine) >= 6 else {}; G["h"].update(top); G["m"].update(twin_lists(D[fine], Vd[fine], [T], top=25) if len(fine) >= 6 else {})
        if top: rest = [c for c in fine if c not in top[T][0]]; G["j"].update(twin_lists(D[rest], Vd[rest], [T]) if len(rest) >= 6 else {})
        own = [c for c in C if c in fast.COINS]; G["k"].update(twin_lists(D[own], Vd[own], [T]))
    return C, G
def openings(C, ls, Z=3., hold=4, hedge=None, L=24, raw=False, rand=False, first_day=True):
    """Positions on 15-minute bars. A bar is stamped at its start: the close of hour h is the close of the bar h:45, where the position is decided."""
    if rand: rng = np.random.default_rng(9); ls = {T: (c, np.array([rng.choice([k for k in range(len(c)) if k != i], 5, replace=False) for i in range(len(c))])) for T, (c, _) in ls.items()}
    p = positions(C, ls, Z=Z, L=L, raw=raw, hedge=None).to_numpy(); prev = np.vstack([np.zeros(p.shape[1]), p[:-1]]); new = np.where((p != prev) & (p != 0), p, 0.); q = pd.DataFrame(new, C.index, C.columns)
    if not first_day: q[q.index.day == 1] = 0.
    if hedge:
        for T, T1 in zip(list(ls), list(ls)[1:] + [C.index[-1] + pd.Timedelta("1h")]):
            c, tw = ls[T]; M = np.eye(len(c)); M[np.arange(len(c))[:, None], tw] -= .2; m = (q.index >= T) & (q.index < T1); q.loc[m, c] = q.loc[m, c].to_numpy() @ M
    q = q.loc[:, (q != 0).any()]; q.index = q.index + pd.Timedelta("45min"); f = pd.date_range(C.index[0], C.index[-1] + pd.Timedelta("45min"), freq="15min"); return q.reindex(f).fillna(0).rolling(hold, min_periods=1).sum()
def fetch():
    C, G = setup(); hu, U, out = CACHE / "quarter.pkl", pd.read_pickle(CACHE / "hourly_USDT.pkl")["close"], {}; need = {("BTC", "USDT", str(d)[:7]) for d in pd.date_range(os.environ.get("TWINS_FIRST", "2017-08"), LAST, freq="MS")}
    for ls in G.values():
        for T, (c, tw) in ls.items():
            for x in c:
                b = x.split("_")[0]; s = U[b].first_valid_index() if b in U else None
                for m in [str(d)[:7] for d in (T, T + pd.DateOffset(months=1)) if str(d)[:7] <= LAST]:      # the month after too: a bet opened in the last hour must find its way out
                    need |= ({(b, "USDT", m)} if s is not None and str(s)[:7] <= m else set()) | ({(b, "BTC", m)} if s is None or str(s)[:7] >= m else set())
    need = sorted(need); assert max(m for *_, m in need) <= LAST
    def one(k):
        c, q, m = k
        try: z = zipfile.ZipFile(io.BytesIO(get(f"https://data.binance.vision/data/spot/monthly/klines/{c}{q}/15m/{c}{q}-15m-{m}.zip")))
        except Exception as e: return str(e)
        x = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 4]); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); return pd.Series(x[4].to_numpy(), pd.to_datetime(np.where(x[0] < 1e14, x[0], x[0] // 1000), unit="ms").floor("15min"))
    with ThreadPoolExecutor(40) as ex: got = list(ex.map(one, need))
    bad = [(k, g) for k, g in zip(need, got) if isinstance(g, str)]; print(len(need), "months asked,", len(bad), "missing", bad[:12], flush=True); S = {}
    for (c, q, _), g in zip(need, got):
        if not isinstance(g, str): S.setdefault((c, q), []).append(g)
    S = {k: pd.concat(v) for k, v in S.items()}; S = {k: v[~v.index.duplicated()].sort_index() for k, v in S.items()}; btc = S["BTC", "USDT"].ffill()
    for c in {c for c, _ in S}:
        u = S.get((c, "USDT")); b = S.get((c, "BTC")); b = b * btc.reindex(b.index, method="ffill") if b is not None else None; x = u if b is None else b if u is None else pd.concat([b[b.index < u.index[0]], u]); out[c] = x
    pd.DataFrame(out).sort_index().asfreq("15min").to_pickle(hu); print("coins", len(out))
def series(j):
    """The candidate's daily gain after costs and funding, as a share of ONE bet's size (0.01 = 1 % of a bet), and the bets open at once."""
    g = j; C, G = setup(); Q = pd.read_pickle(CACHE / "quarter.pkl"); p = openings(C, G[g]); used = list(p); X = pd.DataFrame({c: Q[c.split("_")[0]].where((Q.index >= C[c].first_valid_index()) & (Q.index <= C[c].last_valid_index() + pd.Timedelta("45min"))) for c in used})["2017-12":].astype("float64"); p = p.reindex(X.index).fillna(0)
    px = fast.panel_from(X, "15min"); out = {}
    for late in (0, 1): h, _, gg, c, f, _, _ = fast.run(p, px, late); out[f"{g}{' late' if late else ''}"] = (gg - c - f).sum(axis=1).resample("D").sum(); n = h.abs().sum(axis=1)
    d = pd.DataFrame(out)["2018":]; e = 1 + .1 * d[g].cumsum(); print(g, "| each bet 10 % of a fixed account: a year %", {k: round(1000 * d[k].mean() * 3.65, 1) for k in d}, "by year", {int(y): round(10 * v.sum(), 1) for y, v in d[g].groupby(d.index.year)}, "| worst fall, % of the starting account", round(100 * float((e.cummax() - e).max()), 1), "worst day", round(10 * d[g].min(), 1), "| most bets at once", int(n.max()), "hours with a bet, of 100", round(100 * float((n > 0).mean()), 1), flush=True); return d
def share():
    """For the crossings: twins/share/signals/. `opening_*`: AGAINST the coin, 1 hour, known at the hour's close; `gap_ours`: the coin's side while its 24-hour gap is 3 usual gaps or more (failed: no gain either way)."""
    C, G = setup(); px = fast.panel_from(C, "1h"); o = HERE / "share"
    for g, n in (("h", "opening_top50"), ("j", "opening_51_100"), ("k", "opening_ours"), ("m", "opening_top25")):
        p = openings(C, G[g], hold=1); p = p[p.index.minute == 45]; p.index = p.index - pd.Timedelta("45min"); print(n, fast.share_signal(n, p.reindex(C.index), px, 1, folder=o))
    K = fast.panel("1h"); V = pd.DataFrame(1., K["close"].index, K["close"].columns); ls = twin_lists(K["close"].resample("D").last(), V.resample("D").sum(), renewals(K["close"], 3, 1)); print("gap_ours", fast.share_signal("gap_ours", -positions(K["close"], ls, hedge=None), K, 24, folder=o))
def once():
    """fast.py keeps a bet at constant size, buying more all the way down for free. Here the quantity is bought ONCE: in at the close of the decision (or 15 minutes later), out 60 minutes after, 19 bps of cost."""
    C, G = setup(); Q = pd.read_pickle(CACHE / "quarter.pkl").ffill(limit=8); out = {}
    for g in "hjmk":
        p = openings(C, G[g], hold=1); p = p[p.index.minute == 45]["2017-12":]; b = p.stack(); b = b[b != 0]; T = [t for t, _ in b.index]; N = [c.split("_")[0] for _, c in b.index]; ix, col = Q.index, {c: i for i, c in enumerate(Q)}; v = Q.to_numpy(); i = ix.get_indexer(T); j = np.array([col[c] for c in N]); r = {}
        for late in (0, 1):
            e = np.minimum(i + 4 + late, len(v) - 1); x = b.to_numpy() * (v[e, j] / v[i + late, j] - 1) - 2 * fast.COST; ok = np.isfinite(x); d = pd.Series(x[ok], pd.DatetimeIndex(T)[ok].normalize()).groupby(level=0).sum(); d = d.reindex(pd.date_range("2018-01-01", "2021-12-31")).fillna(0); r["late" if late else "at once"] = {"bets": int(ok.sum()), "bps a bet": round(1e4 * float(x[ok].mean()), 1), "middle bet": round(1e4 * float(np.median(x[ok])), 1), "sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2)}
        out[g] = r; print(g, json.dumps(r), flush=True)
    (HERE / "opening_once.json").write_text(json.dumps(out, indent=1) + "\n")
_S = []
def go1(j):
    if not _S: C, G = setup(); _S.extend([C, G, pd.read_pickle(CACHE / "quarter.pkl")])
    C, G, Q = _S; name, g, k = j; p = openings(C, G[g], **{x: y for x, y in k.items() if x != "way"})
    if "way" in k: p = p.where(np.sign(p) == k["way"], 0)
    used = [c for c in p if p[c].abs().sum() > 0]; X = pd.DataFrame({c: Q[c.split("_")[0]].where((Q.index >= C[c].first_valid_index()) & (Q.index <= C[c].last_valid_index() + pd.Timedelta("45min"))) for c in used})["2017-12":].astype("float64"); p = p[used].reindex(X.index).fillna(0) * .2
    live = X.ffill().notna() & X[::-1].ffill()[::-1].notna(); p = p.mul(live.sum(axis=1) / len(used), axis=0); px = fast.panel_from(X, "15min"); o = fast.judge(p, px, name, save=False, verbose=False); d, l = o["as decided"], o["1 bar late"]
    r = {"name": name, "sharpe": d["sharpe"], "t": d["t"], "15 min late": [l["sharpe"], l["t"]], "gross": d["sharpe before costs"], "x2 cost": d["at double cost, sharpe"], "trades a day": d["trades a day"], "gain a trade, bps, before / after costs / late after": [d["gain a trade before costs, bps of its size"], d["after costs"], l["after costs"]], "won": d["won after costs, of 100"], "win/loss": d["average win / average loss, after costs"], "longs, shorts": d["longs, shorts: after costs, bps"], "by year": d["sharpe by year"], "distance to 2 % a day": d.get("distance to 2 % a day"), "over size": float((p.abs() > 1).to_numpy().mean())}
    if name[1:2] == ")":
        h, _, gg, c, f, _, n = fast.run(p, px, 0); w = gg - c - f; by = w.sum().sort_values(ascending=False); day = lambda x: x.sum(axis=1).div(n).resample("D").sum(); q = day(w); r["without its 5 best coins"] = {"coins": list(by.index[:5]), "sharpe": fast.sh(day(w.drop(columns=by.index[:5])))}; r["without its 10 best days"] = fast.sh(q.drop(q.nlargest(10).index)); r["coins above 0"] = f"{int((by > 0).sum())} of {len(by)}"
    print(json.dumps(r), flush=True); return r
if __name__ == "__main__":
    if sys.argv[1] == "fetch": fetch()
    elif sys.argv[1] == "share": share()
    elif sys.argv[1] == "once": once()
    elif sys.argv[1] == "series": pd.concat([series(g) for g in "hjkm"], axis=1).to_csv(HERE / "opening_daily.csv.gz", float_format="%.6g")
    else:
        from concurrent.futures import ProcessPoolExecutor
        J = [("h) 50 most traded, alone", "h", {}), ("i) with twins", "h", {"hedge": 1}), ("j) ranks 51 to 100", "j", {}), ("k) the bot's 25", "k", {})] + [(f"near {g}: {k} {v}", g, {k: v}) for g in "hk" for k, v in (("Z", 2.), ("Z", 4.), ("hold", 2), ("hold", 6))]
        J.insert(4, ("m) the 25 most traded at the time", "m", {}))
        if sys.argv[1] == "what": J = [(f"{g}: {n}", g, k) for g in "hk" for n, k in (("own move, no twin", {"raw": True}), ("twins at random", {"rand": True}), ("last hour's gap", {"L": 1}), ("without the 1st of the month", {"first_day": False}))]
        with ProcessPoolExecutor(2) as ex: (HERE / f"opening{'_what' if sys.argv[1] == 'what' else ''}.json").write_text(json.dumps(list(ex.map(go1, J)), indent=1) + "\n")
