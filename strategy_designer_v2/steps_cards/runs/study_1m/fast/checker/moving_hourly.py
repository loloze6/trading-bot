"""Direction 21, part 7: two of its ten hourly strategies on five coins that are not ours, rebuilt from Binance's raw hourly bars and the plans' words, against the author's days/.
  CACHE=DIR VENV_PYTHON moving_hourly.py THEIR_moving_FOLDER    -> moving_hourly.json
af0a2b52ce62: Saturday's move (its size against the usual hour) is followed from Monday 00:00 for 48 hours. ac4f19e93ef6: on Saturday and Sunday, the move of the hour 00:00 to 01:00 is reversed for 24 hours.
Why this can't leak: windows end at the bar, a position earns from the next close; 2021-06 to 2024-12 only."""
import json, os, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import fetch_all_15m as A, rebuild_bot as R
from moving_fetch import rows
D = Path(os.environ["CACHE"]) / "mv"; COINS = ["SOL", "BNB", "LINK", "MATIC", "APT"]; N = {"af0a2b52ce62": 48, "ac4f19e93ef6": 24}
def bars(c):
    f = D / f"h_{c}.pkl"
    if f.exists(): return pd.read_pickle(f)
    ks = [k for k in A.ls(f"data/futures/um/monthly/klines/{c}USDT/1h/", "Key") if k.endswith(".zip") and "2021-06" <= k[-11:-4] <= "2024-12"]
    with ThreadPoolExecutor(6) as ex: x = pd.concat(ex.map(lambda k: rows(k, [0, 4, 8]), ks))
    x.index = pd.to_datetime(x[0], unit="ms"); x = x[~x.index.duplicated()].sort_index(); x = x[:x.index[x[8] > 0][-1]]; gone = pd.date_range(x.index[0], x.index[-1], freq="h").difference(x.index); add = [rows(f"data/futures/um/daily/klines/{c}USDT/1h/{c}USDT-1h-{d}.zip", [0, 4, 8]) for d in sorted({f"{t:%Y-%m-%d}" for t in gone})]
    for a in add: a.index = pd.to_datetime(a[0], unit="ms")
    x = pd.concat([x] + add); x = x[~x.index.duplicated()].sort_index()[4]; x = x.reindex(pd.date_range(x.index[0], "2024-12-31 23:00", freq="h")).ffill(); x.to_pickle(f); return x
def forecast(n, c):
    r = c / c.shift(1) - 1; nxt = c.index + pd.Timedelta("1h")
    if n == "af0a2b52ce62": e = c.shift(24); return R.graded((e / e.shift(24) - 1) / (e / e.shift(1) - 1).rolling(720).std() / 24 ** .5, 500, 120).where((nxt.weekday == 0) & (nxt.hour == 0), 0.0)
    return -R.graded(r / r.rolling(24).std(), 60, 20).where((nxt.weekday >= 5) & (nxt.hour == 1), 0.0)
def job(a):
    c, M = a; x = bars(c); vol = (x / x.shift(1) - 1).rolling(1440).std() * 8760 ** .5; out = []
    for n in N:
        ref = pd.read_csv(Path(M) / "days" / f"{n}.csv.gz", parse_dates=["day"]); ref = ref[ref.coin == c + "USD"]; f = forecast(n, x).fillna(0); b = R.SLIP["slippage_bps"].get(c + "USD", R.SLIP["slippage_bps"]["default"]) / 1e4
        for k, q in ref.groupby("window"):
            w = R.W[int(k[1:]) - 1]["test"]; m = (x.index >= w["start"]) & (x.index <= w["end"] + " 23:59"); p = x[m].to_numpy(); o = pd.DataFrame(R.account(f[m].to_numpy(), vol[m].to_numpy(), p, p, N[n], b, R.SLIP["fee_bps"] / 1e4), x.index[m], ["pos", "V"]); e = o.groupby(o.index.normalize()).last(); q = q.set_index("day")
            out.append(pd.DataFrame({"n": n, "coin": c, "window": k, "th_pos": q.prev_pos, "my_pos": e.pos.shift(1).reindex(q.index), "th_ret": q.ret, "my_ret": e.V.pct_change().reindex(q.index)}))
    return pd.concat(out)
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: x = pd.concat(ex.map(job, [(c, sys.argv[1]) for c in COINS])).reset_index()
    ok = x.my_ret.notna() & x.th_ret.notna(); x["bad"] = ok & (((x.th_pos - x.my_pos).abs() > 1e-3) | ((x.th_ret - x.my_ret).abs() > 1e-3)); out = {}
    for n, y in x.groupby("n"): out[n] = {"coins": y.groupby("coin").size().to_dict(), "coin-days": len(y), "first day of a window, not compared": int((~ok[y.index]).sum()), "held or traded": int(((y.th_pos != 0) | (y.th_ret != 0)).sum()), "differ": int(y.bad.sum()), "largest gap: position, return": [float((y.th_pos - y.my_pos).abs().max()), float((y.th_ret - y.my_ret).abs().max())], "sum of returns, theirs, mine": [round(float(y.th_ret[ok].sum()), 4), round(float(y.my_ret[ok].sum()), 4)]}
    print(json.dumps(out, indent=1)); print(x[x.bad].head(10).to_string()); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
