"""The bot's strategies on a list of coins that moves, 2022 to 2024 (RUN.md, rules written before).   python = /root/venv/bin/python -W ignore, from fast/
  moving/bot_moving.py data | jobs | run [1d 4h | 1h] | extra | judge [partial]     -> /root/moving/days/<strategy>.csv.gz (coin-days), moving/tables/judge[_partial].json
From direction 1's bot_at_the_time.py (same private copy of the engine, ~/replica); changed: years, perpetual prices, quarterly lists, dead coins carried, two costs. `run` is resumable; never two at once.
Why this can't leak: finished plans on past windows; who is held was decided on the windows before; a quarter's list and costs come from the quarter before; no price after 2024-12-31 is in the folder (asserted)."""
import gzip, io, json, os, shutil, subprocess, sys, time, zipfile
os.environ.setdefault("STUDY_CACHE", "/root/study_cache"); Path_ = __import__("pathlib").Path; Path_(os.environ["STUDY_CACHE"]).mkdir(exist_ok=True)
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "scales"), str(HERE.parent / "events")]; import bot_at_the_time as B
D = Path("/root/moving"); OUT = D / "days"; OUT.mkdir(parents=True, exist_ok=True); JOBS = D / "jobs.json"; LAST = D / "last_day.json"; END = pd.Timestamp("2024-12-31 23:59"); A0 = "2022-01-01"; W19, W27 = 18, 26; name = B.name
COLS = ["open", "high", "low", "close", "volume", "quote_asset_volume", "number_of_trades", "taker_buy_base_asset_volume", "taker_buy_quote_asset_volume"]
OURS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE 1000PEPE".split(); base = lambda p: p[:-4]
def lists(): L = json.loads((HERE / "tables/lists.json").read_text()) | {"c": json.loads((HERE / "tables/settled.json").read_text())["c"]}; return {k: {q: [base(p) for p in v] for q, v in d.items()} for k, d in L.items()}
def data():
    import prices as P; from fetch_binance_daily import ls
    L = lists(); names = sorted({c for k in "ab" for v in L[k].values() for c in v} | set(OURS)); assert not {"ICP", "CVX", "QNT", "MANA"} & set(names); EX = ThreadPoolExecutor(32)
    def spot(c): c = {"LUNA2": "LUNA", "1MBABYDOGE": "1MBABYDOGE"}.get(c, c); return (c.removeprefix("1000"), 1000.) if c.startswith("1000") and c not in ("1000SATS", "1000CAT", "1000CHEEMS") else (c, 1.)
    def month(k):
        b = P._z(f"https://data.binance.vision/{k}"); assert b, k; z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); return d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    def bars(kind, s): ks = [k for k in ls(f"data/{kind}/monthly/klines/{s}USDT/1h/") if k.endswith(".zip") and k[-11:-4] <= "2024-12"]; return ks
    K = {(c, w): ks for (c, w), ks in zip([(c, w) for c in names for w in "ps"], EX.map(lambda a: bars("futures/um" if a[1] == "p" else "spot", a[0] if a[1] == "p" else spot(a[0])[0]), [(c, w) for c in names for w in "ps"]))}
    got = dict(zip([k for v in K.values() for k in v], EX.map(month, [k for v in K.values() for k in v]))); B.DATA.mkdir(exist_ok=True); cov, last, note = {}, {}, {}
    def frame(ks): d = pd.concat([got[k] for k in ks]); d.index = pd.to_datetime(d[0].astype("int64"), unit="ms"); d = d[~d.index.duplicated()].sort_index()[:END]; return d[[1, 2, 3, 4, 5, 7, 8, 9, 10]].set_axis(COLS, axis=1)
    for c in names:
        h = frame(K[c, "p"]); h = h[h.close > 0]; t0 = h.index[0]; note[c] = {"perpetual from": str(t0.date())}; real = h[h.number_of_trades > 0].index[-1]; h = h[:real]
        want = pd.date_range(t0, real, freq="h").difference(h.index); lost = sorted({x.strftime("%Y-%m-%d") for x in want})      # the monthly files miss whole days (2022-02-26 to 28, 2022-04-01 and 02): the daily files have them
        if lost:
            b = [(y, P._z(f"https://data.binance.vision/data/futures/um/daily/klines/{c}USDT/1h/{c}USDT-1h-{y}.zip")) for y in lost]; ok = []
            for y, z in b:
                if z: assert y <= "2024-12-31"; z = zipfile.ZipFile(io.BytesIO(z)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); ok.append(d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float))
            if ok: got["days", c] = pd.concat(ok); x = frame([("days", c)]); h = pd.concat([h, x[x.index.isin(want)]]).sort_index()
            note[c]["days asked again, of them still without a file"] = [len(lost), sum(z is None for _, z in b)]
        if K[c, "s"]:
            s = frame(K[c, "s"]); m = spot(c)[1]; s = s[s.number_of_trades > 0]; s[COLS[:4]] *= m; s[["volume", "taker_buy_base_asset_volume"]] /= m; both = s.index.intersection(h.index[:72]); r = float((s.close[both] / h.close[both]).median()) if len(both) else np.nan; s = s[:t0 - pd.Timedelta("1h")]
            if len(s): g = np.flatnonzero(np.diff(np.append(s.index.values, t0.to_datetime64())) > np.timedelta64(72, "h")); s = s.iloc[(g[-1] + 1 if len(g) else 0):]
            if len(s) and abs(r - 1) < .05: h = pd.concat([s, h]); note[c]["spot before, from"] = str(s.index[0].date())
            elif len(s): note[c]["spot not joined, ratio"] = r
        last[c] = str(real.date()); full = h.reindex(pd.date_range(h.index[0], END.floor("h"), freq="h")); gone = full.close.isna(); full["close"] = full.close.ffill()
        for x in ("open", "high", "low"): full[x] = full[x].fillna(full.close)
        full = full.fillna(0.); note[c]["hours carried"] = int(gone.sum()); note[c]["last day"] = last[c]; big = np.log(full.close).diff().abs(); note[c]["largest hour, x"] = [round(float(np.exp(big.max())), 2), str(big.idxmax())]
        for bar, f in (("1h", "1h"), ("4h", "4h"), ("1d", "D")):
            x = full.resample(f).agg({**{k: "sum" for k in COLS}, "open": "first", "high": "max", "low": "min", "close": "last"}); e = (x.index + pd.Timedelta(bar) - pd.Timedelta("1s")).strftime("%Y-%m-%d %H:%M:%S.999"); x["number_of_trades"] = x.number_of_trades.astype(int); x.insert(5, "close_time", e); x["ignore"] = 0
            x.insert(0, "timestamp", x.index.strftime("%Y-%m-%d" if bar == "1d" else "%Y-%m-%d %H:%M:%S")); x.to_csv(B.DATA / f"kraken_{c}USD_{bar}.csv", index=False); cov[f"kraken_{c}USD_{bar}.csv"] = [{"start": None, "end": "2024-12-31", "source": "Binance spot then its perpetual, for this study only", "recorded": "2026-12-24"}]
    import yaml; (B.DATA / "coverage.yaml").write_text(yaml.safe_dump({"files": cov})); LAST.write_text(json.dumps(last)); (HERE / "tables/prices.json").write_text(json.dumps(note, indent=1) + "\n"); print(len(names), "coins")
def member(which):
    """day x coin: in the list (before the check that it could be run)."""
    days = pd.date_range(A0, "2024-12-31"); L = lists(); cols = sorted({c for k in "ab" for v in L[k].values() for c in v} | set(OURS)); M = pd.DataFrame(False, days, cols)
    if which == "fixed": M[OURS] = True
    else:
        for q, v in L[which].items(): z = pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"); M.loc[q:z, v] = True
    for c, z in json.loads(LAST.read_text()).items():
        if c in M: M.loc[pd.Timestamp(z) + pd.Timedelta("1D"):, c] = False      # a dead coin on no list would add an empty column
    return M
def jobs():
    os.environ["PRICE_SERIES"] = "spot"; sys.path.insert(0, str(HERE.parents[1])); import replay_days as rd, common_record as cr; jr = rd.jr; W = json.loads((B.RS / "04_backtest/windows/research_2016.json").read_text()); held = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; need = {}
    M = member("a") | member("b") | member("fixed"); J = []
    for s in range(W19, W27 + 1): [need.setdefault(h, []).append(s) for h in held[str(s)]]
    for k, steps in need.items():
        r = jr.ROWS[k]; C = {}
        for s in steps: assert A0 <= W[s]["test"]["start"] and W[s]["test"]["end"] <= "2024-12-31"; m = M[W[s]["test"]["start"]:W[s]["test"]["end"]].any(); [C.setdefault(c, []).append(s + 1) for c in m[m].index]
        J.append({"k": k, "plan": str(cr.find_plan(r["run"], r["id"])[0]), "bar": r["bar"], "coins": C})
    J.sort(key=lambda j: ({"1d": 0, "4h": 1, "1h": 2}[j["bar"]], j["k"])); JOBS.write_text(json.dumps(J)); print(len(J), "strategies; coin-windows", {b: sum(len(w) for j in J if j["bar"] == b for w in j["coins"].values()) for b in ("1d", "4h", "1h")})
def one(j, cr, bt, pool, W, want=None, out=OUT):
    t = time.time(); plan = Path(j["plan"]); cfg = plan.with_name(plan.stem + "_config.json"); dest = D / "raw" / name(j["k"]); shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes()); want = want or j["coins"]; coins = list(j["coins"] | want)
    per = cr.coin_windows(W, coins, cr.coins.usable, cr.coins.plan_warmup(sys.executable, cfg, j["bar"]), None, j["bar"]); left = {}
    for c in coins:
        for why, ks in per[c][1].items(): n = len(set(ks) & set(want.get(c, []))); left[why.split(":")[0][:45]] = left.get(why.split(":")[0][:45], 0) + n
    def call(c):
        keep = [w for w in per[c][0] if w in want.get(c, [])]
        if not keep: return 0, []
        s = f"{c}USD"; ok, bad = cr.rb.run_part(sys.executable, cfg, cr.rb.protocol(sys.executable, s, j["bar"], None, [W[w - 1] for w in keep], [f"{x}USD" for x in coins]), keep, dest / s, dest / s / "windows"); return len(ok), [(c, *b) for b in bad]
    R = list(pool.map(call, coins)); n, bad = sum(a for a, _ in R), [b for _, x in R for b in x]; d = pd.DataFrame(columns=["day", "coin", "window", "ret", "prev_pos", "turn"])
    if n: subprocess.run([sys.executable, str(B.RS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); d = bt.book_days(dest, coins); assert d.day.max() <= pd.Timestamp("2024-12-31") and d.day.min() >= pd.Timestamp(A0)
    f = out / f"{name(j['k'])}.csv.gz"; tmp = f.with_suffix(".tmp"); d.to_csv(tmp, index=False, float_format="%.7g", compression="gzip"); tmp.replace(f); shutil.rmtree(dest); return n, sum(len(w) for w in want.values()), bad, {k: v for k, v in left.items() if v}, time.time() - t
def run(bars, limit=None):
    cr, bt = B.engine(); W = json.loads(cr.WINDOWS.read_text()); todo = [j for j in json.loads(JOBS.read_text()) if j["bar"] in bars and not (OUT / f"{name(j['k'])}.csv.gz").exists()][:limit]; t0 = time.time(); print(len(todo), "to run", flush=True)
    with ThreadPoolExecutor(4) as pool:
        for i, j in enumerate(todo, 1):
            try: n, asked, bad, left, s = one(j, cr, bt, pool, W); print(i, len(todo), j["bar"], j["k"][:50], f"{n} of {asked} coin-windows, {s:.0f} s, failed {len(bad)}", [b[:3] for b in bad[:2]], bad[0][3][-200:] if bad else "", "left out", left, f"| {(time.time() - t0) / 60:.0f} min", flush=True)
            except Exception as e: print(i, "FAILED", j["k"][:60], type(e).__name__, str(e)[:300], flush=True)
def extra():
    """The coin-windows only list (c) needs, kept apart (days_c/): the coins that had fallen out of the 25."""
    cr, bt = B.engine(); W = json.loads(cr.WINDOWS.read_text()); M = member("c"); o = D / "days_c"; o.mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        for j in json.loads(JOBS.read_text()):
            want = {}
            for s in sorted({w for v in j["coins"].values() for w in v}): m = M[W[s - 1]["test"]["start"]:W[s - 1]["test"]["end"]].any(); [want.setdefault(c, []).append(s) for c in m[m].index if s not in j["coins"].get(c, [])]
            if want and not (o / f"{name(j['k'])}.csv.gz").exists(): n, asked, bad, left, s = one(j, cr, bt, pool, W, want, o); print(j["bar"], j["k"][:50], want, f"{n} of {asked}, {s:.0f} s, failed {len(bad)}", bad[:1], left, flush=True)
def judge(partial):
    os.environ["PRICE_SERIES"] = "spot"; sys.path[:0] = [str(HERE.parent), str(HERE.parents[1])]; import fast, replay_days as rd; jr, bt = rd.jr, rd.bt; J = {j["k"]: j for j in json.loads(JOBS.read_text())}; use = {k for k, j in J.items() if (OUT / f"{name(k)}.csv.gz").exists() and (not partial or j["bar"] != "1h")}
    must = {k for k, j in J.items() if not partial or j["bar"] != "1h"}; assert use == must, f"{len(must - use)} strategies not run"
    held = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; W = json.loads((B.RS / "04_backtest/windows/research_2016.json").read_text()); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r))
    R = {k: pd.read_csv(OUT / f"{name(k)}.csv.gz", parse_dates=["day"]) for k in use}; P, share = [], {}
    for s in range(W19, W27 + 1):
        a, z = W[s]["test"]["start"], W[s]["test"]["end"]; w = jr.weights(held[str(s)], None, "erc", frozenset(range(1, s + 1)), alls); share[a] = round(100 * sum(v for k, v in w.items() if k in use) / sum(w.values()))
        for k, v in w.items():
            if k in use: d = R[k]; d = d[(d.day >= a) & (d.day <= z) & (d.window.astype(str) == f"w{s + 1}")].fillna(0).copy(); d[["ret", "prev_pos", "turn"]] *= v; P.append(d.assign(sk=f"{s}|{k}"))
    x = pd.concat(P, ignore_index=True); assert len(x); x["coin"] = x.coin.str.removesuffix("USD"); e = x.coin.map({c: bt.engine_cost(c) for c in x.coin.unique()}); x["g"] = x.ret + x.turn * e; X = x; x = x.groupby(["day", "coin"])[["g", "prev_pos", "turn"]].sum(); day, coin = x.index.get_level_values(0), x.index.get_level_values(1)
    L = lists(); top = pd.DataFrame(False, pd.date_range(A0, "2024-12-31"), sorted(set(coin)))
    for q, v in L["top12"].items(): top.loc[q:pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), [c for c in v if c in top]] = True
    fd = pd.read_pickle("/root/pos_data/perps.pkl")["funding"].resample("D").sum(min_count=1); fd.columns = [base(p) for p in fd]; F = fd.stack().reindex(x.index); f = np.where(F.isna(), np.where(x.prev_pos > 0, .000237, 0), F); f_unit = np.where(F.isna(), np.nan, F); f_unit = np.where(np.isnan(f_unit), np.where(x.prev_pos > 0, .000237, 0), f_unit); at = lambda M: M.reindex(columns=sorted(set(coin))).fillna(False).astype(bool).stack().reindex(x.index).fillna(False).to_numpy(bool); bps = np.where(at(top), 9.5e-4, 15e-4) * .82
    days = pd.date_range(A0, "2024-12-31"); fn = fast.sh
    def book(M, only=None):
        M = M & (True if only is None else pd.DataFrame({c: only(c) for c in M}, M.index)); now, was = at(M), at(M.shift(1, fill_value=False)); t = x.turn * now + x.prev_pos.abs() * (now != was); net = x.g * now - t * bps - x.prev_pos * f * now; n = pd.Series(now, x.index).groupby(level=0).sum().reindex(days).fillna(0); g = lambda y: y.groupby(level=0).sum().reindex(days).fillna(0).div(n.replace(0, np.nan)).fillna(0); return g(net), n, g(x.g * now), g(t)
    def seats(M):
        """The same list, each strategy's money spread over the coins of the day it could be run on (the main line leaves their share idle); and the part of (strategy, window, coin on the list) it could not be run on, by year, %."""
        m = M.reindex(columns=sorted(set(M) | set(X.coin))).fillna(False).astype(bool); st, wst = m.stack(), m.shift(1, fill_value=False).stack(); ix = pd.MultiIndex.from_frame(X[["day", "coin"]]); now, was = st.reindex(ix).fillna(False).to_numpy(bool), wst.reindex(ix).fillna(False).to_numpy(bool); n = pd.Series(now, X.index, dtype=float).groupby([X.sk, X.day]).transform("sum")
        b_ = pd.Series(bps, x.index).reindex(ix).to_numpy(); f_ = pd.Series(f_unit, x.index).reindex(ix).to_numpy(); t = X.turn * now + X.prev_pos.abs() * (now != was); q = (X.g * now - t * b_ - X.prev_pos * f_ * now) / n.replace(0, np.nan).to_numpy(); d = q.fillna(0).groupby(X.day).sum().reindex(days).fillna(0); had = X.groupby("sk").coin.agg(set); lo = {}
        for sk, coins in had.items(): s = int(sk.split("|")[0]); a, z = W[s]["test"]["start"], W[s]["test"]["end"]; on = m[a:z].any(); on = set(on[on].index); y = lo.setdefault(int(a[:4]), [0, 0]); y[0] += len(on - coins); y[1] += len(on)
        return d, {y: round(100 * u / v) for y, (u, v) in lo.items()}
    def show(b): d, n, g, t = b; k = fast.distance(d); c = lambda r: (1 + r * k.get("size there", 0)); return {"sharpe": fn(d), "years": {int(y): fn(v) for y, v in d.groupby(d.index.year)}, "% a year at a 20 % worst fall": round(100 * (float(c(d).prod()) ** (365 / len(d)) - 1), 1), "before costs and funding": fn(g), "earned a dollar traded, bps": round(1e4 * float(g.sum() / t.sum()), 1), "coins a day": {int(y): round(float(v.mean()), 1) for y, v in n.groupby(n.index.year)}}
    Ma, Mb, Mf = member("a"), member("b"), member("fixed"); BK = {"(a) most traded": book(Ma), "fixed": book(Mf), "(a), ours only": book(Ma, lambda c: c in OURS), "(a), the others only": book(Ma, lambda c: c not in OURS)}; q = days >= "2022-04-01"; out = {"partial": partial, "part of the weight run, %": share, "coin-windows run": int(sum(d.groupby(["coin", "window"]).ngroups for d in R.values()))}
    for k, v in BK.items(): out[k] = show(v)
    SA, SF = seats(Ma), seats(Mf); out["(a) most traded"]["could not be run, %"], out["fixed"]["could not be run, %"] = SA[1], SF[1]
    for nm, (d, _) in (("(a), only the seats that could work", SA), ("fixed, only the seats that could work", SF)): out[nm] = {"sharpe": fn(d), "years": {int(y): fn(v) for y, v in d.groupby(d.index.year)}}
    Bb, Fb = [tuple(y[q] for y in b) for b in (book(Mb), book(Mf))]; out["(b) open on Kraken, from 2022-04"], out["fixed, from 2022-04"] = show(Bb), show(Fb); bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].reindex(days).fillna(0); out["the replay, Kraken's prices"] = {"sharpe": fn(bot), "years": {int(y): fn(v) for y, v in bot.groupby(bot.index.year)}}; out["fixed here against the replay, correlation"] = round(float(BK["fixed"][0].corr(bot)), 2)
    def diff(a, b):
        A = np.c_[a, b]; n = len(A) // 30; Z = A[:n * 30].reshape(n, 30, 2); rng = np.random.default_rng(0); s = lambda y: y.mean(0) / y.std(0, ddof=1) * 365 ** .5; X = np.array([np.subtract(*s(Z[rng.integers(0, n, n)].reshape(-1, 2))) for _ in range(2000)]); return {"sharpe, difference": round(float(np.subtract(*s(A))), 2), "error (one standard deviation)": round(float(X.std()), 2), "5 to 95 of 100": [round(float(v), 2) for v in np.percentile(X, [5, 95])], "draws at 0.2 or more, of 100": round(100 * float((X >= .2).mean()))}
    out["(a) less fixed"] = diff(BK["(a) most traded"][0], BK["fixed"][0]); out["(a) less fixed, only the seats that could work"] = diff(SA[0], SF[0]); out["(b) less fixed, from 2022-04"] = diff(Bb[0], Fb[0]); worse = [y for y in (2022, 2023, 2024) if out["(a) most traded"]["years"][y] < out["fixed"]["years"][y]]; out["years where (a) is lower"] = worse
    out["ANSWER"] = "not judged: fixed does not look like the replay" if out["fixed here against the replay, correlation"] < .8 and not partial else ("worth a proposal" if out["(a) less fixed"]["sharpe, difference"] >= .2 and len(worse) <= 1 else "not worth a proposal") + (" (PARTIAL)" if partial else "")
    n = "judge" + ("_partial" if partial else ""); (HERE / f"tables/{n}.json").write_text(json.dumps(out, indent=1) + "\n"); pd.DataFrame({k: v[0] for k, v in BK.items()} | {"(b)": book(Mb)[0]}).to_csv(HERE / f"{n}_daily.csv.gz", float_format="%.7g"); [print(k, "|", json.dumps(v)) for k, v in out.items()]
if __name__ == "__main__": a = sys.argv; {"data": data, "jobs": jobs, "extra": extra, "run": lambda: run([x for x in a[2:] if not x.isdigit()] or ["1d", "4h", "1h"], next((int(x) for x in a[2:] if x.isdigit()), None)), "judge": lambda: judge("partial" in a)}[a[1]]()
