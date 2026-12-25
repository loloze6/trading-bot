"""Dig 18, pull: runs the coin-windows the common records lack.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore pull/fill_all.py   -> /root/pull/fill_all/<strategy>.pkl (outside git)
For the choice of v28 again (asked by the study session, 06:05 Paris): the 291 books that were v28's candidates or its judge's, every window 1 to 32 missing in the record and in fill/ (10,101 in all, with fill.py's). Why missing: the records say "the dates were not fetched" or a longer warm-up of that time. They can be run now. Same engine calls as joined_replay.one, spot prices, plans unchanged. proof: windows that are in a record, run again and compared.
Why this can't leak: finished plans on past windows; who is let in at a date is not made again."""
import os, sys, warnings; warnings.filterwarnings("ignore"); os.environ["PRICE_SERIES"] = "spot"; sys.argv = ["complete.py", "spot"]
import shutil, subprocess, time, re; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import pandas as pd; sys.path.insert(0, str(Path(__file__).resolve().parent)); import complete as C
jo, cr, W, bt = C.jo, C.cr, C.W, C.jo.bt; O = Path("/root/pull"); coins = C.cn.common_record_coins(); wi = pd.Series({q: i + 1 for i, y in enumerate(W) for q in pd.date_range(y["test"]["start"], y["test"]["end"])})
def one(x, want, pool):
    r = C.ROWS[x]; cfg, bar = C.plan(r); dest = O / "raw" / jo.name(x); shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes()); by = {}
    for c, i in sorted(want): by.setdefault(c, []).append(i)
    def go(cw): c, ws = cw; s = f"{c}USD"; ok, bad = cr.rb.run_part(sys.executable, cfg, cr.rb.protocol(sys.executable, s, bar, None, [W[w - 1] for w in ws], [f"{q}USD" for q in coins]), ws, dest / s, dest / s / "windows"); return len(ok), [(c, b[0], str(b[1])[-200:]) for b in bad]
    R = list(pool.map(go, by.items())); n, bad = sum(q[0] for q in R), sum((q[1] for q in R), [])
    d = None
    if n: subprocess.run([sys.executable, str(jo.STEPS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); d = bt.book_days(dest, coins).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]
    shutil.rmtree(dest); return d, n, bad
if __name__ == "__main__":
    (O / "fill_all").mkdir(exist_ok=True); order = {"4h": 0, "1h": 1, "1d": 2}; H = pd.read_pickle(O / "holes.pkl"); H = H[H.miss > 0]; t0 = time.time(); H["o"] = H.bar.map(order); H = H.sort_values(["o", "key"])
    with ThreadPoolExecutor(4) as pool:
        for n_, x in enumerate(H.key, 1):
            f = O / "fill_all" / f"{jo.name(x)}.pkl"; r = C.ROWS[x]
            if f.exists(): continue
            d = pd.read_csv(jo.STEPS / "04_backtest" / r["run"] / "common/backtests" / r["id"] / "chart_bars.csv.gz", usecols=["coin", "window"]).drop_duplicates(); have = {(a[:-3], int(b[1:])) for a, b in zip(d.coin, d.window)}; g = O / "fill" / f"{jo.name(x)}.pkl"; e = pd.read_pickle(g)[0] if g.exists() else None
            if e is not None: e = e.reset_index(); have |= set(zip(e.coin.str[:-3], e.day.map(wi)))
            z = C.reasons(r, coins); m = {(c, i) for c in coins for i in z[c][0]} - have; d, n, bad = one(x, m, pool) if m else (None, 0, []); pd.to_pickle((d, bad), f); print(n_, len(H), r["bar"], f"{n} of {len(m)}, not run {len(bad)}", bad[:1], f"{(time.time() - t0) / 60:.0f} min", flush=True)
    print("END", flush=True)
