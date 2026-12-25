"""The windows missing from v8's final test (RUN.md).   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/final_v8/run.py prices | proof | run | whole
prices: the committed Kraken spot files of the 7 coins, cut at 2026-08-31. proof: windows the old test has, run again, compared. run: the missing ones. whole: old records plus the new windows, in /root/final_v8/whole.
Why this can't leak: finished plans, one coin at a time; no price after 2026-08-31 in the folder the engine reads (asserted); gains are not read here."""
import importlib.util as iu, json, shutil, subprocess, sys, time; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path; import pandas as pd, yaml
H = Path(__file__).resolve().parent; sp = iu.spec_from_file_location("five", H.parent / "five/run.py"); V = iu.module_from_spec(sp); sp.loader.exec_module(V); O = Path("/root/final_v8"); V.P = P = O / "prices"; V.END = END = "2026-08-31"; COINS = ["XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB"]; G = "final_" + "-".join(COINS); S = V.REPO / "strategy_designer_v2/steps_cards"
MARK = json.loads((S / f"orchestration/combine/final_tests/{G}.json").read_text()); assert MARK["coins"] == COINS and not set(COINS) & {"ICP", "CVX", "QNT", "MANA"}
B = [{"k": k, "plan": MARK["plans"][k]["plan"], "bar": MARK["plans"][k]["plan"].rsplit("_", 1)[1][:-3]} for k in MARK["books"]]; CNT = pd.read_csv(H / "tables/count.csv")
def olddir(k): run, i = k.split("__", 1); d = S / "04_backtest" / run / G / "backtests" / i; assert (d / "run.md").exists(), d; return d
def prices():
    P.mkdir(parents=True, exist_ok=True); cov = {}; src = V.REPO / "trading-bot/local_data"
    for c in COINS:
        for b in ("1h", "4h", "1d"):
            n = f"kraken_{c}USD_{b}.csv"; a = (src / n).read_text().splitlines(); keep = [a[0]] + [x for x in a[1:] if x[:10] <= END]; assert keep[-1][:10] <= END; (P / n).write_text("\n".join(keep) + "\n"); cov[n] = [{"start": None, "end": keep[-1][:10], "source": "Kraken spot, the committed file cut at 2026-08-31", "recorded": "2026-12-25"}]; print(n, keep[1][:10], keep[-1][:10])
    (P / "coverage.yaml").write_text(yaml.safe_dump({"files": cov}))
def one(s, want, eng, pool, dest):
    """want: {coin: [windows]}. The same call as common_record.backtest's, on these windows only; then step 4's chart files."""
    cr, bt, W = eng; cfg = (V.RS / s["plan"]).with_name((V.RS / s["plan"]).stem + "_config.json"); shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes()); assert cfg.read_bytes() == (olddir(s["k"]) / "config.json").read_bytes(), "another config than the old test's"
    call = lambda c: cr.rb.run_part(sys.executable, cfg, cr.rb.protocol(sys.executable, f"{c}USD", s["bar"], None, [W[w - 1] for w in want[c]], [f"{x}USD" for x in COINS]), want[c], dest / f"{c}USD", dest / f"{c}USD" / "windows")
    R = dict(zip(want, pool.map(call, want))); bad = [(c, b[0], b[1], str(b[2]).strip().splitlines()[-1][:300] if len(b) > 2 and b[2] else "") for c, (_, x) in R.items() for b in x]; n = sum(len(a) for a, _ in R.values()); (dest / "done.json").write_text(json.dumps({"rows": {c: a for c, (a, _) in R.items()}, "stopped": bad}, default=str))
    if n: subprocess.run([sys.executable, str(V.RS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); assert (dest / "chart_bars.csv.gz").exists(), list(dest.iterdir())
    return n, bad
def same_rows(a, b): return len(a) == len(b) and a.reset_index(drop=True).equals(b.reset_index(drop=True))
def proof():
    last = max(pd.read_csv(olddir(s["k"]) / "chart_bars.csv.gz", usecols=["timestamp"]).timestamp.max() for s in B); print("last bar of the old records:", last); assert str(last)[:10] <= END
    eng = V.engine(); n = ok = tr = 0; bad = []
    for s in B:
        cr, bt, W = eng; per = V.windows(cr, W, s, COINS)[1]; mine = {(c, w) for c in COINS for w in per[c][0]}; z = CNT[CNT.strategy == s["k"]]; asked = {(c, int(w)) for c, w, a in zip(z.coin, z.window, z.asked) if str(a) in ("True", "1", "1.0")}; assert mine == asked, (s["k"], sorted(mine ^ asked)[:8])
    print("the count remade: the same windows asked for,", len(CNT[CNT.state == "ABSENT WITHOUT A REASON"]), "absent without a reason")
    with ThreadPoolExecutor(4) as pool:
        for s in B:
            z = CNT[(CNT.strategy == s["k"]) & (CNT.state == "present")]; want = {c: [w for w in (24, 28) if w in set(z[z.coin == c].window)] for c in ("LINK", "SHIB")}; want = {c: w for c, w in want.items() if w}; d = O / "proof" / V.nm(s["k"]); m, stop = one(s, want, eng, pool, d); assert not stop, stop
            for f in ("chart_bars", "chart_trades"):
                a, b = pd.read_csv(olddir(s["k"]) / f"{f}.csv.gz"), pd.read_csv(d / f"{f}.csv.gz"); cols = [c for c in a.columns if c in b.columns]
                for c, ws in want.items():
                    for w in ws:
                        x, y = (t[(t.coin == f"{c}USD") & (t.window.astype(str).str.lstrip("w") == str(w))][cols] for t in (a, b)); eq = same_rows(x, y); n += 1; ok += eq; tr += len(x) if f == "chart_trades" else 0; eq or bad.append((V.nm(s["k"]), f, c, w, len(x), len(y)))
            print(s["bar"], V.nm(s["k"]), m, "windows", flush=True)
    print("PROOF", ok, "of", n, "tables identical,", tr, "trades", bad); (H / "tables/proof.json").write_text(json.dumps({"tables compared": n, "identical": ok, "trades in them": tr, "different": bad, "last bar of the old records": str(last)}, indent=1) + "\n"); assert not bad
def run():
    todo = {V.nm(k) for k in CNT[CNT.state == "ABSENT WITHOUT A REASON"].strategy}; assert not todo & {x[0] for x in json.loads((H / "tables/proof.json").read_text())["different"]}, "a strategy to run does not come back identical"; eng = V.engine(); t = time.time(); tot = 0
    with ThreadPoolExecutor(4) as pool:
        for s in B:
            z = CNT[(CNT.strategy == s["k"]) & (CNT.state == "ABSENT WITHOUT A REASON")]; want = {c: sorted(int(w) for w in g.window) for c, g in z.groupby("coin")}
            if not want: continue
            d = O / "new" / V.nm(s["k"])
            if (d / "done.json").exists(): continue
            n, bad = one(s, want, eng, pool, d); tot += n; print(s["bar"], V.nm(s["k"]), n, "of", len(z), bad, f"| {(time.time() - t) / 60:.0f} min", flush=True)
    print("END final", flush=True)
def whole():
    rows = []; shutil.rmtree(O / "whole", ignore_errors=True)
    for s in B:
        d = O / "whole/backtests" / s["k"].split("__", 1)[1]; d.mkdir(parents=True); new = O / "new" / V.nm(s["k"]); z = CNT[(CNT.strategy == s["k"]) & (CNT.state == "ABSENT WITHOUT A REASON")]; ask = {(c, int(w)) for c, w in zip(z.coin, z.window)}; J = json.loads((new / "done.json").read_text()) if ask else {"stopped": [], "rows": {}}; stop = {(c, int(w)): why for c, w, *why in J["stopped"]}
        for f in ("chart_bars", "chart_trades"):
            a = pd.read_csv(olddir(s["k"]) / f"{f}.csv.gz", dtype=str, keep_default_na=False)
            if ask and (new / f"{f}.csv.gz").exists():
                b = pd.read_csv(new / f"{f}.csv.gz", dtype=str, keep_default_na=False); k = lambda t: set(zip(t.coin, t.window)); assert not k(a) & k(b); a = pd.concat([a, b])
                if f == "chart_bars": got = {(c.removesuffix("USD"), int(w.lstrip("w"))) for c, w in k(b)}; assert got == ask - set(stop), (s["k"], sorted((ask - set(stop)) ^ got)); rows += [(s["k"], s["bar"], c, w, "run" if (c, w) in got else "stopped: " + "; ".join(map(str, stop[c, w]))) for c, w in sorted(ask)]
            a.to_csv(d / f"{f}.csv.gz", index=False)
        shutil.copy(olddir(s["k"]) / "config.json", d)
    R = pd.DataFrame(rows, columns=["strategy", "bar", "coin", "window", "what"]); R.to_csv(H / "tables/added.csv", index=False); print(len(R), "windows asked,", int((R.what == "run").sum()), "added,", R[R.what != "run"].values.tolist()); assert len(R) == 163
if __name__ == "__main__": {"prices": prices, "proof": proof, "run": run, "whole": whole}[sys.argv[1]]()
