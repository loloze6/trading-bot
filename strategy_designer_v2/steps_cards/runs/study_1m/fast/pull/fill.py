"""Dig 18, pull: runs the coin-windows the common records lack.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore pull/fill.py proof | run   -> /root/pull/fill/<strategy>.pkl (outside git)
Why: complete.py found 3,757 coin-windows, asked for by a book let in by today's rule, without a row; the records say "the dates were not fetched" or a longer warm-up of that time. They can be run now. Same engine calls as joined_replay.one, spot prices, plans unchanged. proof: windows that are in a record, run again and compared.
Why this can't leak: finished plans on past windows; who is let in at a date is not made again."""
import os, sys, warnings; warnings.filterwarnings("ignore"); os.environ["PRICE_SERIES"] = "spot"; what = sys.argv[1]; sys.argv = ["complete.py", "spot"]
import shutil, subprocess, time, re; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import pandas as pd; sys.path.insert(0, str(Path(__file__).resolve().parent)); import complete as C
jo, cr, W, bt = C.jo, C.cr, C.W, C.jo.bt; O = Path("/root/pull"); coins = C.cn.common_record_coins(); wi = pd.Series({q: i + 1 for i, y in enumerate(W) for q in pd.date_range(y["test"]["start"], y["test"]["end"])})
def asked():
    a = {}
    for k, v in pd.read_pickle(O / "who.pkl").items():
        for x in v["today"]["in"]: a.setdefault(x, set()).add(k + 1)
    return a
def one(x, want, pool):
    r = C.ROWS[x]; cfg, bar = C.plan(r); dest = O / "raw" / jo.name(x); shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes()); by = {}
    for c, i in sorted(want): by.setdefault(c, []).append(i)
    def go(cw): c, ws = cw; s = f"{c}USD"; ok, bad = cr.rb.run_part(sys.executable, cfg, cr.rb.protocol(sys.executable, s, bar, None, [W[w - 1] for w in ws], [f"{q}USD" for q in coins]), ws, dest / s, dest / s / "windows"); return len(ok), [(c, b[0], str(b[1])[-200:]) for b in bad]
    R = list(pool.map(go, by.items())); n, bad = sum(q[0] for q in R), sum((q[1] for q in R), [])
    d = None
    if n: subprocess.run([sys.executable, str(jo.STEPS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); d = bt.book_days(dest, coins).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]
    shutil.rmtree(dest); return d, n, bad
if __name__ == "__main__":
    A = asked(); (O / "fill").mkdir(exist_ok=True); order = {"1d": 0, "4h": 1, "1h": 2}
    with ThreadPoolExecutor(4) as pool:
        if what == "proof":
            for b in ("1d", "4h", "1h"):
                x = next(k for k in sorted(A) if C.ROWS[k]["bar"] == b); ref = pd.read_pickle(O / "days" / f"{jo.name(x)}.pkl"); t = time.time(); d, n, bad = one(x, {("BTC", 25), ("ETH", 26)}, pool); j = d.join(ref, rsuffix="_r", how="left"); print(b, n, "windows", len(j), "days, matched", int(j.ret_r.notna().sum()), "largest gap: return", float((j.ret - j.ret_r).abs().max()), "position", float((j.prev_pos - j.prev_pos_r).abs().max()), f"{time.time() - t:.0f} s", bad, flush=True)
            sys.exit()
        t0 = time.time(); J = []
        for x, ws in A.items():
            d = pd.read_pickle(O / "days" / f"{jo.name(x)}.pkl").reset_index(); have = set(zip(d.coin.str.removesuffix("USD"), d.day.map(wi))); z = C.reasons(C.ROWS[x], coins); m = {(c, i) for c in coins for i in ws if (c, i) not in have and i in z[c][0]}
            if m: J.append((x, m))
        J.sort(key=lambda j: (order[C.ROWS[j[0]]["bar"]], j[0])); print(len(J), "strategies", sum(len(m) for _, m in J), "coin-windows", flush=True)
        for n_, (x, m) in enumerate(J, 1):
            f = O / "fill" / f"{jo.name(x)}.pkl"
            if f.exists(): continue
            d, n, bad = one(x, m, pool); pd.to_pickle((d, bad), f); print(n_, len(J), C.ROWS[x]["bar"], f"{n} of {len(m)}, not run {len(bad)}", bad[:1], f"{(time.time() - t0) / 60:.0f} min", flush=True)
        print("END", flush=True)
