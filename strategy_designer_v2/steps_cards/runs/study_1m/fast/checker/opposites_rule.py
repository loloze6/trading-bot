"""Dig 19, the one rule rebuilt (author: opposites/RUN.md part 4, commit cf5b7f76a8a, read as a MISS on A and B). Own lists (opposites_lists.py, made before the rule), own prices, own reading of funding; nothing of the author imported, their daily file read only to compare at the end.
  CACHE=DIR COSTS=by_coin.csv BOT=bot_days.csv.gz [THEIRS=rule_days.csv.gz] VENV_PYTHON -W ignore opposites_rule.py fetch | marks | run    -> opposites_rule.json
WRITTEN BEFORE ANY NUMBER OF MINE (25 December, 17:30 Paris).
BOOK. Bitcoin 1 held, the list's other coins sold for 1 in equal parts, set again at each close. A = places 1 to 60, B = 101 to 160; spot lists to 2021-12 (bitcoin pays 0.0237 % a day, the author's stated choice), perpetuals and their funding from 2022. Costs on every dollar moved: the measured one by coin and year, else 9.5 / 15 / 25 bps by place (to 50, 100, beyond). Sized to 10 % a year by the 90 days before (60 at least); a quarter to it, three quarters to the bot.
RULE. L = sum over 90 days of (average listed coin less bitcoin); tomorrow out, both sides, if L > 0. No day counted before L exists.
ASKED OF THE RESULT. HOLDS if both lists miss the +0.2 on my prices and the eight main figures come back within 0.05 (A) and 0.08 (B). A MISS CAN BE FALSE TOO, so also: (1) token exchanges, all of them; (2) costs at nothing and doubled: is it the cost that makes it miss; (3) my own bot days (engine's costs) in place of theirs; (4) is "standing aside does harm since 2022, -0.17 (0.05)" the choice of days, or just being out of something that paid: calendars moved at random; and its error when months, 90-day blocks or halves of the coins are redrawn; (5) one day late; (6) the most one coin takes, on the mark, share of the day; largest share of any day beside it.
Why this can't leak: lists read the 90 days before a month; sizes and L are shifted by one day; marks only say what was lost; no day after 2026-08-31 is asked for or kept."""
import io, json, os, sys, zipfile; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
import fetch_all_15m as A
from moving_lists import V, base
C = Path(os.environ["CACHE"]); H = Path(__file__).resolve().parent; END = pd.Timestamp("2026-08-31"); D1 = pd.Timedelta("1D"); FU = C / "opp_fund"; FU.mkdir(exist_ok=True); MK = C / "opp_mark"; MK.mkdir(exist_ok=True)
LP = pd.read_csv(H / "opposites_lists.csv.gz", parse_dates=["month"]); LS = pd.read_csv(H / "opposites_lists_spot.csv.gz", parse_dates=["month"]); LP = LP[LP.month >= "2022"]
SWAP = {"spot": {"COCOS": ("2021-01-23", 1000), "DREP": ("2021-04-02", 100), "BTCST": ("2021-03-19", .1), "SUN": ("2021-06-18", .001)}, "perp": {"BNX": ("2023-02-22", .01)}}
def arch(k):
    for i in range(5):
        try: z = zipfile.ZipFile(io.BytesIO(A.get(V + k))); return z.open(z.namelist()[0]).read()
        except RuntimeError as e:
            if "404" in str(e): return None
        except Exception: pass
    raise RuntimeError("failed " + k)
def fetch():
    J = sorted({(c, str(m)[:7]) for c, m, p in zip(LP.coin, LP.month, LP.place) if p <= 160} | {("BTC", str(m)[:7]) for m in LP.month.unique()}); J = [j for j in J if not (FU / f"{j[0]}_{j[1]}.pkl").exists()]
    def one(j):
        b = arch(f"data/futures/um/monthly/fundingRate/{j[0]}USDT/{j[0]}USDT-fundingRate-{j[1]}.zip"); x = None
        if b is not None: x = pd.read_csv(io.BytesIO(b)); x = pd.Series(x.iloc[:, -1].astype(float).to_numpy(), pd.to_datetime(x.iloc[:, 0], unit="ms")).resample("D").sum()
        pd.to_pickle(x, FU / f"{j[0]}_{j[1]}.pkl"); return x is not None
    with ThreadPoolExecutor(32) as ex: r = list(ex.map(one, J))
    print("funding, coin-months asked", len(r), "found", sum(r), flush=True)
def prices(swap=True):
    out = {}
    for n, f in (("perp", "opp_raw.pkl"), ("spot", "opp_spot.pkl")):
        X = pd.read_pickle(C / f); ok = X["dollars"] > 0; c = X["close"].where(ok); hi = X["high"].where(ok)
        if swap:
            for k, (d, m) in SWAP[n].items(): b = c.index < d; c.loc[b, k] *= m; hi.loc[b, k] *= m
        out[n] = c.ffill(), hi
    return out
def costs():
    K = pd.read_csv(os.environ["COSTS"], index_col=0); K = K[[k for k in K if len(k) == 4]].map(lambda x: float(str(x).split("±")[0]) if str(x)[:1].isdigit() else np.nan) / 1e4
    def f(c, place, y): b = base(c + "USDT"); v = K.at[b, str(max(y, 2022))] if b in K.index else np.nan; return v if v == v else (9.5 if place <= 50 else 15 if place <= 100 else 25) / 1e4
    return f
RATE = costs()
def book(P, lo, hi, late=False, cost=1., keep=None, least=None):
    """day by day at size 1: net, average coin less bitcoin, legs, cost of moving in or out, coins; and each coin's share"""
    R = []; W = {}; old = {}; least = least or (8 if lo == 1 else 15)
    for src, L, a, z in (("spot", LS, "2018-01-01", "2021-12-31"), ("perp", LP, "2022-01-01", END)):
        cl = P[src][0]; rr = cl.pct_change(fill_method=None); rr = rr.fillna(0); G = dict(list(L.groupby("month")))
        for m in pd.date_range(a, z, freq="MS"):
            g = G.get(m); g = g[g.place.between(lo, hi) & (g.coin != "BTC")] if g is not None else []
            if keep is not None and len(g): g = g[g.coin.isin(keep)]
            if len(g) < least: old = {}; continue
            cs = ["BTC", *g.coin]; w = np.r_[1., -np.ones(len(g)) / len(g)]; k = np.array([RATE(c, p, m.year) for c, p in zip(cs, [1, *g.place])]) * cost; T = pd.date_range(m, m + pd.offsets.MonthEnd(0)); r = rr.reindex(index=T, columns=cs).fillna(0).to_numpy()
            if late: X = rr.shift(-1).reindex(index=T, columns=cs).fillna(0).to_numpy()
            else: X = r
            if src == "perp":
                f = np.zeros_like(r)
                for i, c in enumerate(cs):
                    q = FU / f"{c}_{str(m)[:7]}.pkl"; x = pd.read_pickle(q) if q.exists() else None
                    if x is not None: f[:, i] = x.reindex(T).fillna(0)
            else: f = np.zeros_like(r); f[:, 0] = .000237
            new = dict(zip(cs, w)); rt = dict(zip(cs, k)); first = sum(abs(new.get(c, 0) - old.get(c, 0)) * rt.get(c, .0025 * cost) for c in set(new) | set(old))
            for i, t in enumerate(T):
                mv = w * X[i]; fu = -w * f[i]; g1 = 1 + mv.sum() + fu.sum(); aft = w * (1 + X[i]) / g1; end = i == len(T) - 1; c_ = 0 if end else float(np.abs(aft - w) @ k)
                R.append((t, mv[0] + fu[0], mv[1:].sum() + fu[1:].sum(), c_ + (first if i == 0 else 0), r[i, 1:].mean() - r[i, 0], np.abs(w) @ k, len(g)))
                if end: old = dict(zip(cs, aft))
            W[m] = (g.coin.tolist(), len(g))
    d = pd.DataFrame(R, columns=["t", "bit", "sold", "cost", "lead", "enter", "coins"]).set_index("t"); d["net"] = d.bit + d.sold - d.cost; assert d.index.max() <= END; return d, W
vol = lambda x: x.rolling(90, min_periods=60).std().shift(1) * 365 ** .5
sh = lambda x: float(x.mean() / x.std() * 365 ** .5)
def out_in(d, n=90): L = d.lead.rolling(n, min_periods=n).sum().shift(1); return (L <= 0).astype(float).where(L.notna())
def pair(bot, d, g, run=None, share=.25, full=None):
    """run: the same book filled at other prices; size and calendar stay those of the closes"""
    s = .1 / vol(d.net); e = d if run is None else run.reindex(d.index); h = g.fillna(1); net = h * e.net - (h - h.shift(1).fillna(h.iloc[0])).abs() * d.enter; b = bot * .1 / vol(bot); shift = 1 if run is not None else 0
    y = lambda x: (s * x).shift(shift); u = pd.DataFrame({"bot": b, "rule": y(net), "plain": y(e.net), "g": g, "s": s}).dropna(); o = u.copy(); o["R"] = (1 - share) * u.bot + share * u.rule; o["P"] = (1 - share) * u.bot + share * u.plain; return o
def fall(x): v = (1 + x).cumprod(); return float((1 - v / v.cummax().clip(lower=1)).max())
def three(o, a="2018", z="2026"): q = o[a:z]; return [round(sh(q.bot), 2), round(sh(q.R) - sh(q.bot), 3), round(sh(q.P) - sh(q.bot), 3), round(sh(q.R) - sh(q.P), 3)]
def err(o, a, n, k=2000, seed=0):
    q = o[a:][["bot", "R", "P"]].to_numpy(); m = len(q) // n; q = q[:m * n].reshape(m, n, 3); r = np.random.default_rng(seed); x = q[r.integers(0, m, (k, m))].reshape(k, -1, 3); s = x.mean(1) / x.std(1) * 365 ** .5; return [round(float((s[:, i] - s[:, j]).std()), 3) for i, j in ((1, 0), (2, 0), (1, 2))]
def shifts(bot, d, g, o, n=1000):
    r = np.random.default_rng(7); gg = o.g.to_numpy(); X = d.reindex(o.index); V = []
    for _ in range(n):
        h = pd.Series(np.roll(gg, int(r.integers(90, len(gg) - 90))), o.index); y = o.s * (h * X.net - (h - h.shift(1).fillna(h.iloc[0])).abs() * X.enter); R = .75 * o.bot + .25 * y; V.append([sh(R) - sh(o.bot), sh(R["2022":]) - sh(o.bot["2022":])])
    return np.array(V)
def seasons(d, need=.3):
    v = np.r_[0, d.lead.cumsum().to_numpy()]; S = []; lo = 0; hi = None
    for i in range(1, len(v)):
        if hi is None:
            if v[i] < v[lo]: lo = i
            elif v[i] - v[lo] >= need: hi = i
        elif v[i] > v[hi]: hi = i
        elif v[hi] - v[i] >= need: S.append((lo, hi)); lo, hi = i, None
    return S + ([(lo, hi)] if hi else [])
def marks():
    """Binance's mark, day by day, for each listed coin-month whose traded high stood 30 % or more over the close before"""
    P = prices()["perp"]; up = P[1] / P[0].shift(1) - 1; J = [(c, str(m)[:7]) for c, m, p in zip(LP.coin, LP.month, LP.place) if p <= 160 and c != "BTC" and up.loc[m:m + pd.offsets.MonthEnd(0), c].max() >= .3]
    def one(j):
        f = MK / f"{j[0]}_{j[1]}.pkl"
        if f.exists(): return pd.read_pickle(f) is not None
        b = arch(f"data/futures/um/monthly/markPriceKlines/{j[0]}USDT/1d/{j[0]}USDT-1d-{j[1]}.zip"); x = None
        if b is not None: x = pd.read_csv(io.BytesIO(b), header=None, low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); x = pd.Series(x[2].to_numpy(), pd.to_datetime(x[0], unit="ms")); x = x[~x.index.duplicated()]
        pd.to_pickle(x, f); return x is not None
    with ThreadPoolExecutor(32) as ex: r = list(ex.map(one, J))
    print("marks", len(r), "found", sum(r))
def one_coin(P, W, size):
    """share taken by each coin: from the lowest sum of (move less funding received) x its share to the worst moment after"""
    cl, hi = P["perp"]; prev = cl.shift(1); r = (cl / prev - 1).fillna(0); up = (hi / prev - 1).fillna(0); E = {}
    for m, (cs, n) in W.items():
        if m < pd.Timestamp("2022"): continue
        T = pd.date_range(m, m + pd.offsets.MonthEnd(0)); s = size.reindex(T).fillna(0) / n
        for c in cs:
            q = FU / f"{c}_{str(m)[:7]}.pkl"; f = pd.read_pickle(q) if q.exists() else None; f = f.reindex(T).fillna(0) if f is not None else 0; q = MK / f"{c}_{str(m)[:7]}.pkl"; k = pd.read_pickle(q) if q.exists() else None; u = up[c].reindex(T)
            if k is not None and c != "BNX": u = (k.reindex(T) / prev[c].reindex(T) - 1).fillna(u)
            E.setdefault(c, []).append(pd.DataFrame({"l": s * (r[c].reindex(T) - f), "t": s * np.maximum(u, r[c].reindex(T))}))
    B = []
    for c, v in E.items(): v = pd.concat(v); cum = np.r_[0, v.l.cumsum()]; low = np.minimum.accumulate(cum)[:-1]; x = np.maximum(cum[:-1] + v.t.to_numpy(), cum[1:]) - low; i = int(np.argmax(x)); B.append((round(100 * float(x[i]), 2), c, str(v.index[i].date())))
    return sorted(B, reverse=True)[:4]
def run():
    P = prices(); P0 = prices(False); q = pd.read_csv(os.environ["BOT"], parse_dates=["day"]); q = q[q.book == "replay"].set_index("day").gain_our_cost; bot = q.reindex(pd.date_range(q.index[0], END)).fillna(0); mine = pd.read_pickle(C / "choice82" / "walkday_whole.pkl").reindex(bot.index).fillna(0); T = pd.read_csv(os.environ["THEIRS"], header=[0, 1], index_col=0, parse_dates=True); O = {}
    for n, lo, hi in (("A", 1, 60), ("B", 101, 160)):
        d, W = book(P, lo, hi); g = out_in(d); o = pair(bot, d, g); e = {"from, days": [str(o.index[0].date()), len(o)], "bot; rule less bot, plain less bot, rule less plain": {k: three(o, *v) for k, v in {"all": ("2018", "2026"), "2018-21": ("2018", "2021"), "2022-26": ("2022", "2026"), **{str(y): (str(y), str(y)) for y in range(2020, 2027)}}.items()}, "errors, 30-day then 90-day blocks": {a: [err(o, b, 30), err(o, b, 90)] for a, b in (("all", "2018"), ("2022-26", "2022"))}, "days out, %": [round(100 * float((o.g[a:] == 0).mean())) for a in ("2018", "2022")], "worst fall at equal swing: bot, plain, rule": [round(100 * fall(o[c] * .1 / 365 ** .5 / o[c].std()), 1) for c in ("bot", "P", "R")]}
        t = T[n].dropna(how="all"); j = o.index.intersection(t.index); e["day by day against theirs: link of rule's opposite, plain pair; days in/out that differ"] = [round(float(np.corrcoef(o.rule[j], t.opp[j])[0, 1]), 4), round(float(np.corrcoef(o.P[j], t.plain[j])[0, 1]), 4), int((o.g[j] != t.held[j]).sum())]
        V = shifts(bot, d, g, o); a = three(o)[1], three(o, "2022")[1]; e["calendars at random as good, of 100 (all; 2022-26); their middle; their middle less the plain pair"] = [[round(100 * float((V[:, i] >= a[i]).mean())) for i in (0, 1)], np.median(V, 0).round(2).tolist(), [round(float(np.median(V[:, i])) - three(o, y)[2], 2) for i, y in ((0, "2018"), (1, "2022"))]]
        for k, x in (("no cost", 0.), ("double cost", 2.)): z, _ = book(P, lo, hi, cost=x); w = pair(bot, z, out_in(z)); e[k + " (all; 2022-26)"] = [three(w), three(w, "2022")]
        w = pair(mine, d, g); e["my bot days, engine's costs (all; 2022-26)"] = [three(w), three(w, "2022")]
        z, _ = book(P0, lo, hi); w = pair(bot, z, out_in(z)); e["token exchanges left in (all; 2022-26)"] = [three(w), three(w, "2022")]
        z, _ = book(P, lo, hi, late=True); w = pair(bot, d, g, run=z); e["a day late (all; 2022-26)"] = [three(w), three(w, "2022")]
        for k in (28, 180): w = pair(bot, d, out_in(d, k)); e[f"{k} days (all; 2022-26)"] = [three(w), three(w, "2022")]
        r = np.random.default_rng(3); al = sorted(set(LP.coin) | set(LS.coin)); Q = []
        for _ in range(60): kp = {c for c in al if r.random() < .5}; z, _ = book(P, lo, hi, keep=kp, least=5); w = pair(bot, z, out_in(z)); Q.append([*three(w)[1:], *three(w, "2022")[1:]])
        e["half of the coins at random, 60 draws: middle and spread of (rule, plain, rule less plain), all then 2022-26"] = [np.median(Q, 0).round(2).tolist(), np.std(Q, 0).round(2).tolist()]
        lo_, hi_ = 0., 60.
        for _ in range(50): m = (lo_ + hi_) / 2; lo_, hi_ = (m, hi_) if fall(o.R * m) < .2 else (lo_, m)
        s = .25 * o.s * lo_; e["sold side with the pair at a 20 % worst fall, since 2022: middle, most, %"] = [round(100 * float(x), 1) for x in (s["2022":].median(), s["2022":].max())]; e["most a coin takes, % of the account: held in and out; only when in"] = [one_coin(P, W, s), one_coin(P, W, s * o.g)]; e["largest share of one coin on any day, %, and the jump that makes 3 %"] = [round(100 * float((s / d.coins).dropna()["2022":].max()), 2), round(.03 / float((s / d.coins).dropna()["2022":].max()), 1)]
        S_ = seasons(d); h = g.fillna(1).to_numpy(); v = d.lead.to_numpy(); ins = np.zeros(len(d), bool); D = []
        for a_, b_ in S_: ins[a_:b_] = True; D.append([str(d.index[a_])[:10], str(d.index[b_ - 1])[:10], round(100 * v[a_:b_].sum()), round(100 * v[a_:b_][h[a_:b_] == 0].sum())])
        x = (h == 0) & ~ins; e["seasons: from, to, size, avoided"] = D; e["seasons in all: size, avoided; days out besides, points missed there"] = [sum(k[2] for k in D), sum(k[3] for k in D), int(x.sum()), round(100 * float(d.net[x].sum()))]; O[n] = e; print("\n####", n); [print(" ", k, ":", json.dumps(v_)) for k, v_ in e.items()]
    (H / "opposites_rule.json").write_text(json.dumps(O, indent=1) + "\n")
if __name__ == "__main__": {"fetch": fetch, "marks": marks, "run": run}[sys.argv[1]]()
