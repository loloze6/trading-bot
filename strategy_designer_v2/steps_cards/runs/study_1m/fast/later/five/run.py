"""The 42 strategies of v8 and v28 on SOL, UNI, LINK, XLM, SHIB, every window of research_2016.json to 2021-12-31 (RUN.md).   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/five/run.py prices | same | run | write
prices: Kraken spot's committed files (trading-bot/local_data, read only), cut at 2021-12-31, in /root/five/prices. same: three strategies on ADA and BTC against the committed common records. run: the engine, on /root/replica, one strategy after another; resumable. write: days.csv.gz, strategies.csv, missing.csv; stops if a coin and window has neither rows nor a reason.
Why this can't leak: finished plans, each coin alone; no price after 2021-12-31 is in the folder the engine reads (asserted); no gain is read here."""
import gzip, hashlib, json, os, shutil, subprocess, sys, time; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path; import pandas as pd, yaml
H = Path(__file__).resolve().parent; FA = H.parents[1]; REPO = H.parents[6]; O = Path("/root/five"); P = O / "prices"; RS = Path("/root/replica/strategy_designer_v2/steps_cards"); LINK = Path("/root/replica/trading-bot/local_data"); COINS = ["SOL", "UNI", "LINK", "XLM", "SHIB"]; CHECK = ["ADA", "BTC"]; END = "2021-12-31"
nm = lambda k: hashlib.md5(k.encode()).hexdigest()[:12]; todo = json.loads(Path("/root/two/todo.json").read_text()); assert len(todo) == 42
def prices():
    P.mkdir(parents=True, exist_ok=True); cov = {}; src = REPO / "trading-bot/local_data"
    for c in COINS + CHECK:
        fut = src / f"krakenfutures_{c}USD_price_1h.csv"; print(c, "Kraken Futures' first hour:", fut.read_text().split("\n", 2)[1][:19] if fut.exists() else None)
        for b in ("1h", "4h", "1d"):
            n = f"kraken_{c}USD_{b}.csv"; a = (src / n).read_text().splitlines(); keep = [a[0]] + [x for x in a[1:] if x[:10] <= END]; (P / n).write_text("\n".join(keep) + "\n"); assert keep[-1][:10] <= END; cov[n] = [{"start": None, "end": END, "source": "Kraken spot, the committed file cut at 2021-12-31", "recorded": "2026-12-25"}]
            if b == "1d": print("  spot from", keep[1][:10], "rows", len(keep) - 1)
    (P / "coverage.yaml").write_text(yaml.safe_dump({"files": cov}))
def engine():
    if LINK.is_symlink(): LINK.unlink()
    assert not LINK.exists(); LINK.symlink_to(P); os.environ["PRICE_SERIES"] = "spot"; sys.path[:0] = [str(RS / p) for p in ("orchestration/common_record/helper", "../../live_preparation/coin_choice/helper", "common")]; import common_record as cr, backtest as bt; assert "/root/replica" in cr.__file__ and "/root/replica" in str(cr.rb.BT); return cr, bt, json.loads(cr.WINDOWS.read_text())
def windows(cr, W, s, coins): cfg = (RS / s["plan"]).with_name((RS / s["plan"]).stem + "_config.json"); return cfg, cr.coin_windows([w for w in W if w["test"]["end"] <= END], coins, cr.coins.usable, cr.coins.plan_warmup(sys.executable, cfg, s["bar"]), None, s["bar"])
def one(s, coins, eng, pool, out, only=None):
    cr, bt, W = eng; cfg, per = windows(cr, W, s, coins); dest = O / "raw" / nm(s["k"]); shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes()); t = time.time()
    def call(c):
        keep = [w for w in per[c][0] if not only or w in only]
        return cr.rb.run_part(sys.executable, cfg, cr.rb.protocol(sys.executable, f"{c}USD", s["bar"], None, [W[w - 1] for w in keep], [f"{x}USD" for x in coins]), keep, dest / f"{c}USD", dest / f"{c}USD" / "windows") if keep else ([], [])
    R = dict(zip(coins, pool.map(call, coins))); n = sum(len(a) for a, _ in R.values()); bad = [(c, *b) for c, (_, x) in R.items() for b in x]; d = pd.DataFrame(columns=["day", "coin", "window", "ret", "prev_pos", "turn"])
    if n: subprocess.run([sys.executable, str(RS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); d = bt.book_days(dest, coins); assert d.day.max() <= pd.Timestamp(END)
    (out / f"{nm(s['k'])}.json").write_text(json.dumps({"rows": {c: a for c, (a, _) in R.items()}, "stopped": [[c, b[1], b[2], b[3].strip().splitlines()[-1][:400] if len(b) > 3 and b[3] else ""] for c, *b in [(x[0], x[0], *x[1:]) for x in bad]]}, default=str)); f = out / f"{nm(s['k'])}.csv.gz"; tmp = f.with_suffix(".tmp"); d.to_csv(tmp, index=False, float_format="%.10g", compression="gzip"); tmp.replace(f); shutil.rmtree(dest); return R, n, bad, time.time() - t
def run():
    eng = engine(); t0 = time.time(); order = sorted(todo, key=lambda s: ("1d", "4h", "1h").index(s["bar"]))
    with ThreadPoolExecutor(4) as pool:
        for i, s in enumerate(order, 1):
            if (O / "days" / f"{nm(s['k'])}.csv.gz").exists(): continue
            try: R, n, bad, sec = one(s, COINS, eng, pool, O / "days"); print(i, 42, s["bar"], nm(s["k"]), n, "coin-windows,", {c: len(a) for c, (a, _) in R.items()}, f"{sec:.0f} s, failed {len(bad)}", bad[:1], f"| {(time.time() - t0) / 60:.0f} min", flush=True)
            except Exception as e: print(i, "FAILED", nm(s["k"]), type(e).__name__, str(e)[:300], flush=True)
    print("END five", flush=True)
def write():
    cr, bt, W = engine(); T = H / "tables"; T.mkdir(exist_ok=True); D, miss, hole, asked, ROWS = [], [], [], 0, []; WS = [w for w in W if w["test"]["end"] <= END]
    for s in todo:
        n = nm(s["k"]); d = pd.read_csv(O / "days" / f"{n}.csv.gz"); d["coin"] = d.coin.astype(str).str.removesuffix("USD"); d["day"] = d.day.astype(str).str[:10]; _, per = windows(cr, W, s, COINS); J = json.loads((O / "days" / f"{n}.json").read_text()); stop = {(c, k): f"{why}: {said}" for c, k, why, said in J["stopped"]}; d.insert(0, "name", s["k"]); d.insert(0, "strategy", n); assert not d.duplicated(["coin", "day"]).any() and (not len(d) or d.day.max() <= END); D.append(d[["day", "coin", "strategy", "window", "ret", "prev_pos", "turn"]]); [ROWS.append((n, s["bar"], c, f"w{a[0]}", *a[1:])) for c, v in J["rows"].items() for a in v]
        got = d.groupby(["coin", "window"]).day.agg(["min", "max", "size"])
        for c in COINS:
            why = {k: r for r, ks in per[c][1].items() for k in ks}
            for k, w in enumerate(WS, 1):
                asked += 1; days = (pd.Timestamp(w["test"]["end"]) - pd.Timestamp(w["test"]["start"])).days
                if (c, f"w{k}") in got.index:
                    a = got.loc[(c, f"w{k}")]
                    if why.get(k): hole.append((n, c, k, "rows although left out"))
                    if a["size"] < days - 1 or a["max"] != w["test"]["end"]: hole.append((n, c, k, f"{a['size']} days of {days}, last {a['max']}"))
                elif (c, k) in stop: miss.append((n, s["bar"], c, f"w{k}", w["test"]["start"], w["test"]["end"], stop[c, k]))
                elif k in why: miss.append((n, s["bar"], c, f"w{k}", w["test"]["start"], w["test"]["end"], why[k]))
                else: hole.append((n, c, k, "NO ROW, NO REASON"))
    D = pd.concat(D); D.to_csv(T / "days.csv.gz", index=False); M = pd.DataFrame(miss, columns=["strategy", "bar", "coin", "window", "from", "to", "reason"]); M.to_csv(T / "missing.csv", index=False); pd.DataFrame(ROWS, columns=["strategy", "bar", "coin", "window", "trades", "forecast vs next return", "net return, %"]).to_csv(T / "windows.csv", index=False)
    pd.DataFrame([{"strategy": nm(s["k"]), "bar": s["bar"], "v8 weight": s["weight"].get("v8", 0), "v28 weight": s["weight"].get("v28", 0), "key": s["k"]} for s in todo]).to_csv(T / "strategies.csv", index=False)
    print(len(D), "rows,", D.strategy.nunique(), "strategies; asked for", asked, "with rows", D.groupby(["strategy", "coin", "window"]).ngroups, "without, with a reason", len(M)); print(M.groupby(["coin", "reason"]).size().to_string()); print(D.groupby("coin").window.agg(lambda x: sorted(set(x), key=lambda v: int(v[1:]))).to_string()); print("holes", len(hole), hole[:10]); assert not hole
def same():
    eng = engine(); out = O / "same"; out.mkdir(exist_ok=True); REC = REPO / "strategy_designer_v2/steps_cards/orchestration/common_record"
    with ThreadPoolExecutor(4) as pool:
        for b in ("1d", "4h", "1h"):
            s = next(x for x in todo if x["bar"] == b and x["weight"].get("v8")); R, n, bad, sec = one(s, CHECK, eng, pool, out, {14, 16, 18}); print(b, s["k"], n, bad, f"{sec:.0f} s"); print(R)
if __name__ == "__main__": {"prices": prices, "run": run, "write": write, "same": same}[sys.argv[1]]()
