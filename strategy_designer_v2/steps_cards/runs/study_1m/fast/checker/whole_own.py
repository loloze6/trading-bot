"""Finding 76: v28's honest figure (portfolios/v28/honest.json) read records with holes. Counted, filled and rebuilt here without the author's files.
  PRICE_SERIES=spot STUDY_CACHE=DIR CACHE=DIR VENV_PYTHON -W ignore whole_own.py count | proof | run | judge    -> whole_own_count.json, CACHE/whole/<name>.pkl, whole_own.json
HELD: the strategies the replay held at each date (honest.held.json.gz), window k+1 for the choice made after window k. ASKED: each held strategy x its window x the 25 coins. A coin-window is NOT ASKED when the engine's rule leaves it out, counted here from the price files by my own code: starts in the coin's first 90 days; fewer days (or bars) before it than the plan's warm-up; a hole of more than one day. HOLE = asked, and no row in the committed record.
run: the holes of every held strategy, in the windows held, the plan unchanged, spot prices. proof: windows that ARE in a record, run again.
judge: weights = equal risk on the committed records of the windows before (my own equal_risk), the same for both sides; the day = the coins' mean over the coins with a row. Size = the one that brings the worst fall to 20 %.
Written before any gain of the filled windows: CLAIM HOLDS if my committed side equals honest.daily.csv.gz to 1e-6 a day, my hole shares are within 3 points, and my whole figure is within 2 points of 36.5 % a year and 0.05 of 1.94; and the reason "the size alone" HOLDS if giving the whole record the committed size brings most of the yearly gain back.
Why this can't leak: finished plans on past windows to 2026-08-31; who is held and its weight at a date come from the windows before."""
import gzip, hashlib, json, os, shutil, subprocess, sys, time, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
import rebuild_traded as T; SC, W, ROWS = T.SC, T.W, T.ROWS; C = Path(os.environ["CACHE"]); OUT = C / "whole"; OUT.mkdir(exist_ok=True); H = Path(__file__).resolve().parent; DATA = T.ROOT / "trading-bot/local_data"
HELD = {int(k): v for k, v in json.load(gzip.open(SC / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"].items()}; NAMES = sorted({x for v in HELD.values() for x in v}); nm = lambda k: hashlib.md5(k.encode()).hexdigest()[:12]
COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); REC = lambda k: SC / "04_backtest" / ROWS[k]["run"] / "common/backtests" / ROWS[k]["id"]
def engine():
    sys.path.insert(0, str(H.parents[1])); import joined_replay as jo; assert os.environ["PRICE_SERIES"] == "spot"; return jo
def plan(jo, k): p = jo.cr.find_plan(ROWS[k]["run"], ROWS[k]["id"])[0]; return p.with_name(p.stem + "_config.json")
_b = {}
def stamps(c, bar):
    if (c, bar) not in _b:
        f = DATA / f"kraken_{c}USD_{bar}.csv"; _b[c, bar] = pd.DatetimeIndex(sorted(set(pd.to_datetime(pd.read_csv(f, usecols=["timestamp"]).timestamp, format="ISO8601", utc=True).dt.tz_localize(None)))) if f.exists() else None
    return _b[c, bar]
def asked(c, w, bar, warm):
    """None if the window is asked for, else why not"""
    a, z = pd.Timestamp(W[w - 1]["test"]["start"]), pd.Timestamp(W[w - 1]["test"]["end"])
    for b in dict.fromkeys(("1d", bar)):
        x = stamps(c, b)
        if x is None: return f"no {b} prices"
        if b == "1d" and a < x[0].normalize() + pd.Timedelta(days=90): return "first 90 days"
        if x.searchsorted(a) < -(-warm // pd.Timedelta(b).total_seconds()): return "history shorter than the warm-up"
        d = x[(x >= a) & (x < z + pd.Timedelta("1D"))].normalize().unique()
        if not len(d) or max([(d[0] - a).days, (z - d[-1]).days] + [int(v) - 1 for v in np.diff(d.to_numpy()) / np.timedelta64(1, "D")]) > 1: return "a hole in the prices"
    return None
def record(k): b = pd.read_csv(REC(k) / "chart_bars.csv.gz", usecols=["coin", "window"]).drop_duplicates(); return {(c.removesuffix("USD"), int(w[1:])) for c, w in zip(b.coin, b.window)}
def holes():
    f = C / "whole_holes.pkl"
    if f.exists(): return pd.read_pickle(f)
    jo = engine(); by = {}; [by.setdefault(x, set()).add(k + 1) for k, v in HELD.items() for x in v]
    def one(k):
        bar = ROWS[k]["bar"]; warm = jo.cr.coins.plan_warmup(sys.executable, plan(jo, k), bar); return k, bar, warm, record(k)
    with ThreadPoolExecutor(4) as ex: I = list(ex.map(one, NAMES))
    x = pd.DataFrame([(k, bar, c, w, (c, w) in r, asked(c, w, bar, warm)) for k, bar, warm, r in I for w in sorted(by[k]) for c in COINS], columns=["k", "bar", "coin", "w", "there", "why"]); x.to_pickle(f); return x
def count():
    x = holes(); x["hole"] = ~x.there & x.why.isna(); x["p"] = np.where(x.w <= 18, "2018-21", np.where(x.w <= 27, "2022-24", "2025-26")); o = {"coin-windows, asked, holes": [len(x), int((x.why.isna() | x.there).sum()), int(x.hole.sum())], "not asked, why": x[~x.there].why.value_counts().to_dict(), "there though my rule would not ask": int((x.there & x.why.notna()).sum())}
    for n, y in (("2018-21", x[x.w <= 18]), ("from 2022", x[x.w > 18]), ("2022-24", x[x.p == "2022-24"]), ("2025-26", x[x.p == "2025-26"])): o[n] = {b: {"holes of 100 asked": round(100 * float(z.hole.sum() / (z.hole | z.there).sum()), 1), "without a row of 100 coin-windows": round(100 * float(1 - z.there.mean()), 1), "holes": int(z.hole.sum())} for b, z in y.groupby("bar")}
    t = x[x.bar == "1h"].groupby("k").agg(windows=("w", "nunique"), holes=("hole", "sum"), there=("there", "sum")).sort_values("holes", ascending=False); o["hourly strategies: windows held, holes, there"] = {nm(k): [int(v) for v in r] for k, r in zip(t.index, t.to_numpy())}; z = x[(x.w > 18) & (x.bar == "1h")]; o["hourly from 2022, holes by coin"] = z.groupby("coin").hole.sum().sort_values(ascending=False).to_dict(); o["hourly, holes by window"] = x[x.bar == "1h"].groupby("w").hole.sum().to_dict()
    (H / "whole_own_count.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o))
def go(jo, k, want, pool, tag=""):
    cfg, bar = plan(jo, k), ROWS[k]["bar"]; dest = C / "raw" / f"whole_{nm(k)}{tag}"; shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes()); by = {}; [by.setdefault(c, []).append(w) for c, w in sorted(want)]; rb = jo.cr.rb
    # one call a coin and at most 6 windows, so that four run at a time to the end
    J = [(c, ws[i:i + 6]) for c, ws in by.items() for i in range(0, len(ws), 6)]
    def one(j): c, ws = j; s = f"{c}USD"; ok, bad = rb.run_part(sys.executable, cfg, rb.protocol(sys.executable, s, bar, None, [W[w - 1] for w in ws], [f"{q}USD" for q in COINS]), ws, dest / s, dest / s / f"windows{ws[0]}"); return len(ok), [(c, b[0], str(b[1])[-160:]) for b in bad]
    R = list(pool.map(one, J)); d = None
    if sum(r[0] for r in R): subprocess.run([sys.executable, str(SC / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); d = jo.bt.book_days(dest, COINS)
    shutil.rmtree(dest); return d, sum(r[0] for r in R), sum((r[1] for r in R), [])
def run():
    jo = engine(); x = holes(); x = x[~x.there & x.why.isna()]; t = time.time(); J = sorted(x.groupby("k"), key=lambda j: (["1d", "4h", "1h"].index(ROWS[j[0]]["bar"]), len(j[1]))); print(len(J), "strategies", len(x), "holes", flush=True)
    with ThreadPoolExecutor(4) as pool:
        for i, (k, z) in enumerate(J, 1):
            f = OUT / f"{nm(k)}.pkl"
            if f.exists(): continue
            d, n, bad = go(jo, k, set(zip(z.coin, z.w)), pool); pd.to_pickle((d, n, bad), f); print(i, len(J), ROWS[k]["bar"], f"{n} of {len(z)}", bad[:1], round((time.time() - t) / 60, 1), "min", flush=True)
    print("END", flush=True)
def proof():
    jo = engine()
    with ThreadPoolExecutor(4) as pool:
        for b in ("1d", "4h", "1h"):
            k = [x for x in NAMES if ROWS[x]["bar"] == b][-1]; r = [z for z in sorted(record(k), key=lambda z: (z[1], z[0])) if z[0] in ("ETH", "TRX")][-2:]; d, n, bad = go(jo, k, set(r), pool, "p"); q = jo.bt.book_days(REC(k), COINS); m = d.merge(q, on=["day", "coin", "window"], suffixes=("", "_r")); print(b, r, n, bad, "days", len(d), "matched", len(m), "largest gap ret, position, turn", *[float((m[c] - m[c + "_r"]).abs().max()) for c in ("ret", "prev_pos", "turn")], flush=True)
def days(k):
    f = OUT / f"rec_{nm(k)}.pkl"
    if not f.exists():
        b = pd.read_csv(REC(k) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"]).sort_values(["coin", "window", "timestamp"]); b["position"] = b.position.fillna(0.); g = b.groupby(["coin", "window"]); b["turn"] = (b.position - (g.position.shift(1) * (1 + g.close.pct_change()) / (1 + g.value.pct_change())).fillna(0)).abs().where(lambda v: v > 1e-9, 0.); b["day"] = pd.to_datetime(b.timestamp.str[:10]); d = b.groupby(["coin", "window", "day"], as_index=False).agg(position=("position", "last"), value=("value", "last"), turn=("turn", "sum")); g = d.groupby(["coin", "window"]); d["ret"] = g.value.pct_change(); d["prev_pos"] = g.position.shift(1); d.dropna(subset=["ret"]).drop_duplicates(["day", "coin"])[["day", "coin", "window", "ret", "prev_pos", "turn"]].to_pickle(f)
    return pd.read_pickle(f)
def level(d, size=None):
    """size for a 20 % worst fall (or the one given), % a year, worst fall %, Sharpe, mean and swing of a day in bps, worst fall's dates"""
    s = size or T.table(d)["size"]; e = (1 + s * d).cumprod(); u = 1 - e / e.cummax().clip(lower=1); z = u.idxmax(); a = e[:z].idxmax(); return {"size": round(float(s), 2), "% a year": round(100 * float((1 + s * d).prod() ** (365 / len(d)) - 1), 1), "worst fall %": round(100 * float(u.max()), 1), "from, to": [str(a.date()), str(z.date())], "Sharpe": round(float(d.mean() / d.std() * 365 ** .5), 2), "bps a day: mean, swing": [round(1e4 * float(d.mean()), 2), round(1e4 * float(d.std()), 1)], "days": len(d)}
def books(both=("committed", "whole")):
    with ThreadPoolExecutor(4) as ex: A = dict(ex.map(T.alone, NAMES)); D = dict(zip(NAMES, ex.map(days, NAMES)))
    X = {n: [] for n in both}
    for k, hs in HELD.items():
        a, z = W[k]["test"]["start"], W[k]["test"]["end"]; Q = pd.DataFrame({h: A[h] for h in hs}).fillna(0)[:W[k - 1]["test"]["end"]]; w = dict(zip(hs, T.equal_risk(Q.cov().to_numpy())))
        for h, v in w.items():
            f = OUT / f"{nm(h)}.pkl"; m = pd.read_pickle(f)[0] if f.exists() else None
            for n in both:
                x = D[h] if n == "committed" or m is None else pd.concat([D[h], m]); x = x[(x.day >= a) & (x.day <= z)]; assert not x.duplicated(["day", "coin"]).any(); X[n].append(x.fillna(0).assign(h=h, bar=ROWS[h]["bar"], **{c: x[c].fillna(0) * v for c in ("ret", "prev_pos", "turn")}))
    return {n: pd.concat(x) for n, x in X.items()}
def judge():
    B = books(); eng = lambda c: (T.COST["fee_bps"] + T.COST["slippage_bps"].get(c, T.COST["slippage_bps"]["default"])) / 1e4; O, D, G, BB = {}, {}, {}, {}
    for n, x in B.items():
        x["net"] = x.ret + x.turn * x.coin.map({c: eng(c) for c in x.coin.unique()}) - x.turn * 9.5e-4 * .82 - x.prev_pos.clip(lower=0) * .000237; N = x.groupby("day").coin.nunique(); D[n] = x.groupby("day").ret.sum() / N; G[n] = x.groupby("day").net.sum() / N; BB[n] = {k: x.groupby(["day", "bar"])[k].sum().unstack().fillna(0).div(N, axis=0) for k in ("ret", "net", "turn")}
    ref = pd.read_csv(SC / "orchestration/combine/portfolios/v28/honest.daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; O["committed: days mine, theirs; largest gap a day"] = [len(D["committed"]), len(ref), float((D["committed"] - ref).abs().max())]
    P = {"2018-26": ("2018", "2026"), "2018-21": ("2018", "2021"), "2022-24": ("2022", "2024"), "2025-26": ("2025", "2026"), "2022-26": ("2022", "2026"), "2026": ("2026", "2026")}; sh = lambda v: round(float(v.mean() / v.std() * 365 ** .5), 2)
    O["Sharpe, committed and whole"] = {c: {p: [sh(Q[n][a:b]) for n in B] for p, (a, b) in P.items()} for c, Q in (("engine's costs", D), ("own costs", G))}; O["honest figure, engine's costs"] = {n: level(D[n]) for n in B}; O["honest figure, own costs"] = {n: level(G[n]) for n in B}
    s0, s1 = [O["honest figure, engine's costs"][n]["size"] for n in ("committed", "whole")]; O["why: whole at the committed size; committed at the whole's size"] = [level(D["whole"], s0), level(D["committed"], s1)]
    O["whole, its worst fall, by bar, bps of the account unscaled; committed over the same days"] = {n: {b: round(1e4 * float(v)) for b, v in BB[n]["ret"].loc[slice(*O["honest figure, engine's costs"]["whole"]["from, to"])].sum().items()} for n in B}; O["committed's worst fall days, committed and whole, unscaled %"] = [round(100 * float((1 + D[n].loc[slice(*O["honest figure, engine's costs"]["committed"]["from, to"])]).prod() - 1), 2) for n in B]
    O["Sharpe by bar, own costs, committed and whole"] = {b: {p: [sh(BB[n]["net"][b][a:z]) for n in B] for p, (a, z) in P.items()} for b in ("1d", "4h", "1h")}; O["traded a day %, hourly, 2025-26"] = [round(100 * float(BB[n]["turn"]["1h"]["2025":].mean()), 2) for n in B]
    g = np.random.default_rng(0); u = np.c_[D["committed"], D["whole"].reindex(D["committed"].index).fillna(0)]; L = 60; r = []
    for _ in range(600): i = (g.integers(0, len(u) - L + 1, len(u) // L + 1)[:, None] + np.arange(L)).ravel()[:len(u)]; z = [T.table(pd.Series(u[i, j], D["committed"].index)) for j in (0, 1)]; r.append([z[0]["a year"], z[1]["a year"], z[0]["size"], z[1]["size"]])
    r = np.array(r); O["redrawn, blocks of 60 days: % a year committed, whole (5, 50, 95 of 100); size"] = [[round(float(np.quantile(r[:, j], q)), 1) for q in (.05, .5, .95)] for j in range(4)]; O["whole the lower, of 100"] = round(100 * float((r[:, 1] < r[:, 0]).mean()))
    f = [pd.read_pickle(OUT / f"{nm(k)}.pkl") for k in NAMES if (OUT / f"{nm(k)}.pkl").exists()]; O["filled windows run, not run"] = [sum(x[1] for x in f), sum(len(x[2]) for x in f)]; (H / "whole_own.json").write_text(json.dumps(O, indent=1) + "\n"); pd.to_pickle(B["whole"], C / "whole_book.pkl")
    for k, v in O.items(): print(k, json.dumps(v))
if __name__ == "__main__": {"count": count, "proof": proof, "run": run, "judge": judge}[sys.argv[1]]()
