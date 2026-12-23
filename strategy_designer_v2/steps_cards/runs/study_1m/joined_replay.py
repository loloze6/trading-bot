"""The replay without hindsight from 2022, on the prices the bot trades (joined: spot, then Kraken Futures): each strategy the replay held
from 2022-01 on, its plan unchanged, only in the windows it was held, on the 25 research coins; step 4's own engine calls.
  PRICE_SERIES=joined STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/joined_replay.py run [WORKERS]     resumable; one small file a strategy in joined/
  PRICE_SERIES=spot   ... joined_replay.py proof                                              one strategy on spot against its committed record
  ... joined_replay.py left                                                                  how many are left
Kept per strategy: coin-day return (engine's costs), position at the previous close, share traded (book_days). The raw records stay outside git.
Why this can't leak: finished plans rerun on past windows (to 2026-08-31); who is held in a window was decided on the windows before."""
import gzip, json, os, shutil, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
STEPS = Path(__file__).resolve().parents[2]; HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(STEPS / p) for p in ("orchestration/common_record/helper", "../../live_preparation/coin_choice/helper", "common")]
import common_record as cr, backtest as bt, coins as cn  # noqa
OUT = HERE / "joined"; RAW = Path(os.environ.get("STUDY_CACHE", "/tmp")) / "raw"
W = json.loads(cr.WINDOWS.read_text())
def jobs():
    held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]
    _, rows = bt.version_books("v28"); need = {}
    for k, v in held.items():
        if int(k) >= 18:
            for x in v: need.setdefault(x, []).append(int(k) + 1)
    order = {"1d": 0, "4h": 1, "1h": 2}
    return [(x, sorted(ws), rows[x]) for x, ws in sorted(need.items(), key=lambda t: (order[rows[t[0]]["bar"]], t[0]))]
def name(k): import hashlib; return hashlib.md5(k.encode()).hexdigest()[:12]
def one(j, coins=None, out=None):
    k, ws, r = j; coins = coins or cn.common_record_coins(); dest = RAW / name(k); t = time.time()
    if dest.exists(): shutil.rmtree(dest)
    plan = cr.find_plan(r["run"], r["id"])[0]; bar = cr.header_fields(plan.read_text())["data-bar"]; cfg = plan.with_name(plan.stem + "_config.json")
    per = cr.coin_windows(W, coins, cr.coins.usable, cr.coins.plan_warmup(sys.executable, cfg, bar), None, bar); dest.mkdir(parents=True)
    (dest / "config.json").write_bytes(cfg.read_bytes()); ran, failed = 0, []
    for c in coins:
        keep = [w for w in per[c][0] if w in ws]
        if not keep: continue
        s = f"{c}USD"; pr = cr.rb.protocol(sys.executable, s, bar, None, [W[w - 1] for w in keep], [f"{x}USD" for x in coins])
        ok, bad = cr.rb.run_part(sys.executable, cfg, pr, keep, dest / s, dest / s / "windows"); ran += len(ok); failed += [(c, b[0], b[1]) for b in bad]
    if ran:
        subprocess.run([sys.executable, str(STEPS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True)
        d = bt.book_days(dest, coins)
        if out is not None: return d, time.time() - t, failed
        OUT.mkdir(exist_ok=True); tmp = OUT / (name(k) + ".tmp"); d.to_csv(tmp, index=False, float_format="%.8g", compression="gzip"); tmp.replace(OUT / f"{name(k)}.csv.gz")
    shutil.rmtree(dest); return ran, time.time() - t, failed
def _safe(j):
    try:
        n, s, bad = one(j); return f"{n} runs, {s:.0f}s" + (f", not run {bad[:3]}" if bad else "")
    except Exception as e: return f"FAILED {type(e).__name__}: {str(e)[:200]}"
if __name__ == "__main__":
    J = jobs(); todo = [j for j in J if not (OUT / f"{name(j[0])}.csv.gz").exists()]
    if sys.argv[1] == "left": print(len(todo), "of", len(J), "left"); sys.exit()
    if sys.argv[1] == "proof":
        assert cn.PRICE_SERIES == "spot"
        j = min(J, key=lambda j: len(j[1])); d, sec, bad = one(j, ["BTC", "ADA"], "x"); r = j[2]
        ref = bt.book_days(bt.STEPS / "04_backtest" / r["run"] / "common/backtests" / r["id"], ["BTC", "ADA"]); m = d.merge(ref, on=["day", "coin"], suffixes=("", "_ref"))
        print(j[0][:60], j[1], "rows", len(d), "matched", len(m), "largest gap ret", (m.ret - m.ret_ref).abs().max(), "position", (m.prev_pos - m.prev_pos_ref).abs().max(), f"{sec:.0f}s", bad); sys.exit()
    assert cn.PRICE_SERIES == "joined"; (OUT).mkdir(exist_ok=True); (OUT / "names.json").write_text(json.dumps({name(j[0]): j[0] for j in J}, indent=1) + "\n"); t0 = time.time()
    with ThreadPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as ex:
        for i, (j, res) in enumerate(zip(todo, ex.map(lambda j: _safe(j), todo)), 1): print(i, len(todo), j[2]["bar"], j[0][:50], len(j[1]), "windows held;", res, f"{(time.time()-t0)/60:.0f} min", flush=True)
