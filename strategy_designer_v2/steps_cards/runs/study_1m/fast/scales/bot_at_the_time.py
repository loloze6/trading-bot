"""How much is the bot's replay to 2021 flattered by our 25 coins? Its strategies, unchanged, by the bot's own engine, on the coins most traded AT THE TIME.
  VENV_PYTHON bot_at_the_time.py data | jobs | carry | run [N] | dead | judge      -> bot_at_the_time/<strategy>.csv.gz (coin-days to 2021), bot_at_the_time.json, .md
How: a private copy of the code outside git (~/replica; shared code untouched, not one line changed) whose price folder holds Binance spot's candles, cut at 2021-12-31, under the
engine's file names. The same 77 strategies, windows, weights as the replay without hindsight (choose_trades.py). `run` is resumable, a coin a call.
RULES, written before any result of this file (2026-12-24 Paris), days 2018-09-02 to 2021-12-31:
- Members of a day: the 25 most traded over the 30 days before, ours and others (at_the_time.py). Run: every coin that is a member at least 30 days of a window, in that window; ours too, on
  the SAME Binance prices, so that only the coins differ. The engine's own rules leave out a coin's first 90 days and histories shorter than the warm-up.
- A coin-day counts on a member's days only; entering or leaving the list is charged as a trade of the position held. 9.5 bps x 0.82 and funding as in the replay (usual rate where none is on
  file). Equal shares over the day's members that could be run.
- Three books: M all members; O our coins among them; X the others. And R, the replay as it is (our 25, Kraken).
- "Flattered" is said of a family, or of the bot, if X earns less than half of O per dollar traded; "not flattered" if at least three quarters; between, "in part". The error by drawing the 30-day
  blocks again (1,000 draws): if 0 is within 5 to 95 of 100 for the difference, "uncertain" is added. Families: the brief of the strategy; one table line for those of 3 strategy-windows or
  more, the others together. Also by bar (1d, 4h, 1h).
- ADDED at 02:45 Paris, before the judge was read (a fault found by the study's session on 2022-24): the engine leaves out WHOLE a window a coin does not finish, so a coin that stops in one vanished with
  its loss. Four did (BCC 2018-11-15, BCHSV 2019-04-22, BCHABC 2019-11-28, LEND 2020-10-12). `carry` writes their last price on to the end of the file; `dead` runs those coin-windows alone; they count
  up to their last day, and are sold the day after, at that price.
- What it cannot tell apart: coins picked knowing 2026, and strategies chosen for having worked on those coins (all were confirmed on our coins, on all years). Both make the figures of 2018 to
  2021 too high; X is free of the first and almost of the second.
- Expected: the bot on M between half and three quarters of the replay's Sharpe; the hourly families the most flattered.
- Nothing is chosen from it: a measure, no variant. It says nothing of 2022 on.
Why this can't leak: finished plans on past windows; who is held was decided on the windows before; members from the days before; no price after 2021-12-31 is in the folder."""
import hashlib, io, json, os, re, shutil, subprocess, sys, time, zipfile, urllib.request, warnings; warnings.filterwarnings("ignore")
os.environ.setdefault("STUDY_CACHE", os.path.expanduser("~/study_cache"))
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; REP = Path.home() / "replica"; RS = REP / "strategy_designer_v2/steps_cards"; DATA = REP / "trading-bot/local_data"; OUT = HERE / "bot_at_the_time"; JOBS = Path(os.environ["STUDY_CACHE"]) / "bot_jobs.json"; DEAD = JOBS.with_name("bot_dead.json")
name = lambda k: hashlib.md5(k.encode()).hexdigest()[:12]
def data():
    import at_the_time as W, unseen_coins as U
    px = W.merged("4h"); M = W.members(px, "4h").resample("D").last().fillna(False).astype(bool)["2018-09":]; M = M.loc[:, M.any()]; M.to_pickle(Path(os.environ["STUDY_CACHE"]) / "members.pkl"); names = list(M.columns); assert not U.FINAL & set(names); DATA.mkdir(exist_ok=True)
    def month(k):
        for i in range(5):
            try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/{k}", headers={"User-Agent": "research-client"}), timeout=60).read(); break
            except Exception as e: err = e; time.sleep(2 ** i)
        else: raise err
        z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None); return k.split("/")[4][:-4], d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    with ThreadPoolExecutor(32) as ex: got = list(ex.map(month, [k for ks in ex.map(lambda c: U.fb.ls(f"data/spot/monthly/klines/{c}USDT/1h/"), names) for k in ks if k.endswith(".zip") and k[-11:-4] <= "2021-12"]))
    D = {}; cov = {}
    for c, d in got: D.setdefault(c, []).append(d)
    for c, v in D.items():
        d = pd.concat(v); d.index = pd.to_datetime(d[0].astype("int64"), unit="ms"); d = d[~d.index.duplicated()].sort_index()[:"2021-12-31 23:59"]; d = d[d[8] > 0]; h = d[[1, 2, 3, 4, 5, 7, 8, 9, 10]].set_axis(["open", "high", "low", "close", "volume", "quote_asset_volume", "number_of_trades", "taker_buy_base_asset_volume", "taker_buy_quote_asset_volume"], axis=1)
        for bar, f in (("1h", "1h"), ("4h", "4h"), ("1d", "D")):
            x = h.resample(f).agg({**{k: "sum" for k in h}, "open": "first", "high": "max", "low": "min", "close": "last"}).dropna(subset=["close"]); e = (x.index + pd.Timedelta(bar) - pd.Timedelta("1s")).strftime("%Y-%m-%d %H:%M:%S.999"); x["number_of_trades"] = x.number_of_trades.astype(int); x.insert(5, "close_time", e); x["ignore"] = 0
            x.insert(0, "timestamp", x.index.strftime("%Y-%m-%d" if bar == "1d" else "%Y-%m-%d %H:%M:%S")); x.to_csv(DATA / f"kraken_{c}USD_{bar}.csv", index=False); cov[f"kraken_{c}USD_{bar}.csv"] = [{"start": None, "end": "2021-12-31", "source": "Binance spot, for this study only", "recorded": "2026-12-24"}]
    import yaml; (DATA / "coverage.yaml").write_text(yaml.safe_dump({"files": cov})); print(len(D), "coins")
def jobs():
    import choose_trades as K, common_record as cr      # the real repository's, read only: it finds each plan
    T, _ = pd.read_pickle(K.CACHE); M = pd.read_pickle(Path(os.environ["STUDY_CACHE"]) / "members.pkl"); W = json.loads((RS / "04_backtest/windows/research_2016.json").read_text()); J = []
    import gzip; held = json.load(gzip.open(K.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; need = {}
    for s, hs in held.items():
        if W[int(s)]["test"]["start"] <= "2021-12-31":
            for h in hs: need.setdefault(h, []).append(int(s))
    for k, steps in need.items():
        r = K.jr.ROWS[k]; C = {}
        for s in steps:
            m = M[W[s]["test"]["start"]:W[s]["test"]["end"]].sum()
            for c in m[m >= 30].index: C.setdefault(c, []).append(s + 1)
        J.append({"k": k, "plan": str(cr.find_plan(r["run"], r["id"])[0]), "bar": r["bar"], "coins": C})
    J.sort(key=lambda j: ({"1d": 0, "4h": 1, "1h": 2}[j["bar"]], j["k"])); JOBS.write_text(json.dumps(J)); print(len(J), "strategies", sum(len(j["coins"]) for j in J), "calls", sum(len(w) for j in J for w in j["coins"].values()), "coin-windows", {b: sum(len(j["coins"]) for j in J if j["bar"] == b) for b in ("1d", "4h", "1h")})
def engine():
    os.environ["PRICE_SERIES"] = "spot"; sys.path[:0] = [str(RS / p) for p in ("orchestration/common_record/helper", "../../live_preparation/coin_choice/helper", "common")]; import common_record as cr, backtest as bt; assert str(REP) in cr.__file__ and str(REP) in str(cr.coins.DATA) and str(REP) in str(cr.rb.BT); return cr, bt
def carry():
    J = json.loads(JOBS.read_text()); L = {}
    for c in sorted({c for j in J for c in j["coins"]}):
        for bar, f in (("1h", "h"), ("4h", "4h"), ("1d", "D")):
            p = DATA / f"kraken_{c}USD_{bar}.csv"; x = pd.read_csv(p, dtype={"timestamp": str}); x = x[x.number_of_trades > 0]; t = pd.Timestamp(x.timestamp.iloc[-1]); more = pd.date_range(t, "2021-12-31 23:59", freq=f)[1:]
            if bar == "1h":
                if t >= pd.Timestamp("2021-12-31"): break
                L[c] = str(t.date()); print(c, "stops", t, "at", x.close.iloc[-1])
            y = pd.DataFrame(0, index=range(len(more)), columns=x.columns).astype(object); y["timestamp"] = more.strftime("%Y-%m-%d" if bar == "1d" else "%Y-%m-%d %H:%M:%S"); y["close_time"] = (more + pd.Timedelta(bar) - pd.Timedelta("1s")).strftime("%Y-%m-%d %H:%M:%S.999")
            for k in ("open", "high", "low", "close"): y[k] = x.close.iloc[-1]
            q = p.with_suffix(".tmp"); pd.concat([x, y]).to_csv(q, index=False); q.replace(p)
    DEAD.write_text(json.dumps(L))
def dead():
    cr, bt = engine(); W = json.loads(cr.WINDOWS.read_text()); L = json.loads(DEAD.read_text()); t0 = time.time()
    with ThreadPoolExecutor(4) as pool:
        for j in json.loads(JOBS.read_text()):
            f = OUT / f"{name(j['k'])}.csv.gz"
            if not f.exists(): continue
            d = pd.read_csv(f); has = set(zip(d.coin.str.removesuffix("USD"), d.window)); need = {c: [w for w in j["coins"].get(c, []) if (c, f"w{w}") not in has and W[w - 1]["test"]["start"] <= z] for c, z in L.items()}; need = {c: w for c, w in need.items() if w}
            if need: n, asked, bad, s = one(j, cr, bt, pool, W, need); print(j["bar"], j["k"][:60], f"{n} of {asked}, {s:.0f} s, not run {len(bad)}", bad[:1], f"| {(time.time() - t0) / 60:.0f} min", flush=True)
def one(j, cr, bt, pool, W, only=None):
    t = time.time(); plan = Path(j["plan"]); cfg = plan.with_name(plan.stem + "_config.json"); dest = Path.home() / "replica_raw" / name(j["k"]); shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes()); coins = list(j["coins"]); want = only or j["coins"]
    per = cr.coin_windows(W, coins, cr.coins.usable, cr.coins.plan_warmup(sys.executable, cfg, j["bar"]), None, j["bar"])
    def call(c):
        keep = [w for w in per[c][0] if w in want[c]]
        if not keep: return 0, []
        s = f"{c}USD"; ok, bad = cr.rb.run_part(sys.executable, cfg, cr.rb.protocol(sys.executable, s, j["bar"], None, [W[w - 1] for w in keep], [f"{x}USD" for x in coins]), keep, dest / s, dest / s / "windows"); return len(ok), [(c, *b) for b in bad]
    R = list(pool.map(call, want)); n, bad = sum(a for a, _ in R), [b for _, x in R for b in x]
    if n: subprocess.run([sys.executable, str(RS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); d = bt.book_days(dest, list(want)); assert d.day.max() <= pd.Timestamp("2021-12-31"); OUT.mkdir(exist_ok=True); f = OUT / f"{name(j['k'])}.csv.gz"; d = pd.concat([pd.read_csv(f, parse_dates=["day"]), d]) if only else d; d.to_csv(f.with_suffix(".tmp"), index=False, float_format="%.7g", compression="gzip"); f.with_suffix(".tmp").replace(f)
    shutil.rmtree(dest); return n, sum(len(w) for w in want.values()), bad, time.time() - t
def run(limit):
    cr, bt = engine(); W = json.loads(cr.WINDOWS.read_text()); J = json.loads(JOBS.read_text()); todo = [j for j in J if not (OUT / f"{name(j['k'])}.csv.gz").exists()][:limit]; t0 = time.time()
    with ThreadPoolExecutor(4) as pool:
        for i, j in enumerate(todo, 1):
            try: n, asked, bad, s = one(j, cr, bt, pool, W); print(i, len(todo), j["bar"], j["k"][:60], f"{n} of {asked} coin-windows, {s:.0f} s, not run {len(bad)}", [b[:3] for b in bad[:2]], bad[0][3][-300:] if bad else "", f"| {(time.time() - t0) / 60:.0f} min", flush=True)
            except Exception as e: print(i, "FAILED", j["k"][:60], type(e).__name__, str(e)[:300], flush=True)
def judge():
    import gzip, choose_trades as K, unseen_coins as U; fast, jr = K.fast, K.jr; J = {j["k"]: j for j in json.loads(JOBS.read_text())}; lost = [k for k in J if not (OUT / f"{name(k)}.csv.gz").exists()]
    held = json.load(gzip.open(K.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; W = json.loads((RS / "04_backtest/windows/research_2016.json").read_text()); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); P = []
    M = pd.read_pickle(Path(os.environ["STUDY_CACHE"]) / "members.pkl")
    for c, z in json.loads(DEAD.read_text()).items(): M.loc[z, c] |= M.loc[pd.Timestamp(z) - pd.Timedelta("1D"), c]      # its last day counts; sold the day after
    m = M.stack(); before = M.shift(1).fillna(False).astype(bool).stack(); R = {k: pd.read_csv(OUT / f"{name(k)}.csv.gz", parse_dates=["day"]) for k in J if k not in lost}
    for s, hs in held.items():
        s = int(s); a, z = W[s]["test"]["start"], W[s]["test"]["end"]
        if a > "2021-12-31": continue
        for k, w in jr.weights(hs, None, "erc", frozenset(range(1, s + 1)), alls).items():
            if k in lost: continue
            d = R[k]; d = d[(d.day >= a) & (d.day <= z) & (d.window == f"w{s + 1}")].fillna(0).copy(); d[["ret", "prev_pos", "turn"]] *= w; P.append(d.assign(k=k, step=s, family=k.split("__")[1].split("-")[0], bar=J[k]["bar"]))
    x = pd.concat(P, ignore_index=True); x["coin"] = x.coin.str.removesuffix("USD"); at = pd.MultiIndex.from_frame(x[["day", "coin"]]); now, was = (y.reindex(at).fillna(False).to_numpy(bool) for y in (m, before)); cost = x.coin.map({c: K.bt.engine_cost(c) for c in x.coin.unique()}).to_numpy()
    x["g"] = (x.ret + x.turn * cost) * now; x["t"] = x.turn * now + x.prev_pos.abs() * (now != was); x["in"] = now; F = fast.cs.funding(pd.date_range(x.day.min(), x.day.max()), sorted(x.coin.unique())); F.index.name = F.columns.name = None; f = F.stack().reindex(at).fillna(.000237).to_numpy(); x["net"] = x.g - x.t * K.BPS - x.prev_pos * f * now
    ours = x.coin.isin(fast.COINS).to_numpy(); days = pd.date_range("2018-09-02", "2021-12-31"); bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]["2018-09-02":"2021-12-31"]; out = {"strategies not run": lost, "days": len(days)}; rng = np.random.default_rng(0)
    def book(q): y = x[q & x["in"]]; n = y.groupby("day").coin.nunique(); return (x[q].groupby("day").net.sum() / n).reindex(days).fillna(0), n.reindex(days).fillna(0)
    show = lambda d: {"sharpe": fast.sh(d), "t": U.tt(d), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "a day at a 20 % fall, %": fast.distance(d).get("a day at a 20 % fall, %")}
    for n, q in (("M all members", ours | True), ("O ours among them", ours), ("X the others", ~ours)): d, c = book(q); out[n] = show(d) | {"coins a day": {int(y): round(float(v.mean()), 1) for y, v in c.groupby(c.index.year)}, "correlation with the replay": round(float(d.corr(bot.reindex(days).fillna(0))), 2)}; print(n, out[n])
    out["R the replay as it is"] = show(bot); print("R", out["R the replay as it is"]); out["lines"] = {}
    def line(q):
        e = lambda a: (1e4 * a[0] / a[1], 1e4 * a[2] / a[3]); S = pd.DataFrame({"a": x.g.where(q & ours, 0), "b": x.t.where(q & ours, 0), "c": x.g.where(q & ~ours, 0), "d": x.t.where(q & ~ours, 0), "day": x.day}).groupby(pd.Grouper(key="day", freq="30D")).sum().to_numpy(); o, h = e(S.sum(0)); B = [np.subtract(*e(S[rng.integers(0, len(S), len(S))].sum(0))) for _ in range(1000)]; lo, hi = np.nanpercentile(B, [5, 95])
        word = "earns nothing on ours" if o <= 0 else "flattered" if h < .5 * o else "not flattered" if h >= .75 * o else "in part"; return {"strategy-windows": int(x[q].groupby(["k", "step"]).ngroups), "ours, bps a dollar traded": round(o, 1), "the others": round(h, 1), "ours minus others, 5 to 95 of 100": [round(float(lo), 1), round(float(hi), 1)], "reading": word + (", uncertain" if lo < 0 < hi else "")}
    out["lines"]["the bot"] = line(np.ones(len(x), bool))
    for b in ("1d", "4h", "1h"): out["lines"][f"bar {b}"] = line((x.bar == b).to_numpy())
    n = x.groupby("family").apply(lambda y: y.groupby(["k", "step"]).ngroups); big = n[n >= 3].sort_values(ascending=False).index
    for f_ in big: ids = sorted({k.split("__")[1].rsplit("_", 1)[0].split("_")[-1].split(".")[0] for k in x[x.family == f_].k}); out["lines"][f"brief {f_} ({ids[0]})"] = line((x.family == f_).to_numpy())
    if len(n) > len(big): out["lines"]["the smaller briefs"] = line(~x.family.isin(big).to_numpy())
    asked = sum(len(w) for j in J.values() for w in j["coins"].values()); out["coin-windows run, of those asked"] = [int(sum(d.groupby(["coin", "window"]).ngroups for d in R.values())), asked]
    L = ["# The bot's replay on the coins of the time, to 2021 (`bot_at_the_time.py`)", "", "| Book | Sharpe | t | By year, 2018 to 2021 | A day at a 20 % fall, % | Coins a day |", "|" + "---|" * 6] + [f"| {n} | {out[n]['sharpe']} | {out[n]['t']} | {', '.join(str(v) for v in out[n]['by year'].values())} | {out[n]['a day at a 20 % fall, %']} | {', '.join(str(v) for v in out[n].get('coins a day', {}).values())} |" for n in ("R the replay as it is", "M all members", "O ours among them", "X the others")]
    L += ["", "Earned per dollar traded before costs, bps (cost 9.5):", "", "| | Strategy-windows | Our coins | The others | Difference, 5 to 95 of 100 | Reading |", "|" + "---|" * 6] + [f"| {n} | " + " | ".join(str(v) for v in o.values()) + " |" for n, o in out["lines"].items()] + ["", f"Coin-windows run, of those asked: {out['coin-windows run, of those asked']}. Strategies not run: {len(lost)}."]
    (HERE / "bot_at_the_time.json").write_text(json.dumps(out, indent=1, default=float) + "\n"); (HERE / "bot_at_the_time.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
if __name__ == "__main__": {"data": data, "jobs": jobs, "carry": carry, "dead": dead, "judge": judge, "run": lambda: run(int(sys.argv[2]) if len(sys.argv) > 2 else None)}[sys.argv[1]]()
