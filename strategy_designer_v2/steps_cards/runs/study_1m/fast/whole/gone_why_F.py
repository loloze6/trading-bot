"""Part F: for each record that lost more than the XRP window 20, today's reason for each coin-window gone, and what the old record did there (days held, sum of daily gains). Reads only the 25 common coins (coins.common_record_coins()), nothing after 2026-08-31, writes nothing."""
import os, sys, json; os.environ["PRICE_SERIES"] = "spot"; from pathlib import Path; import pandas as pd
H = Path(__file__).resolve().parent; S = H.parents[3]; sys.path[:0] = [str(S / p) for p in ("orchestration/common_record/helper", "../../live_preparation/coin_choice/helper", "common")]
import common_record as cr, backtest as bt, coins as cn
C = cn.common_record_coins(); W = json.loads(cr.WINDOWS.read_text())
for r in pd.read_csv(H / "F.csv").itertuples():
    run, rid = r.key.split("__", 1); plan = cr.find_plan(run, rid)[0]; warm = cr.coins.plan_warmup(sys.executable, plan.with_name(plan.stem + "_config.json"), r.bar)
    o = bt.book_days(cr.folders(run, S)["backtests"] / rid, C); o["c"] = o.coin.str.removesuffix("USD"); o["d"] = o.day.dt.strftime("%Y-%m-%d"); n = pd.read_csv(H / f"days/F/{r.name}.csv.gz"); k = set(zip(n.day, n.coin)); g = o[[x not in k for x in zip(o.d, o.c)]]
    if len(g) <= 120: print(r.name, "gone", len(g), "warm-up days", warm / 86400, "held", int((g.prev_pos != 0).sum()), "sum of gains %.2f%%" % (100 * g.ret.sum())); continue
    print(r.name, r.key[-60:], "gone", len(g), "warm-up days", warm / 86400); per = cr.coin_windows(W, C, cr.coins.usable, warm, None, r.bar)
    for (c, w), x in g.groupby(["c", "window"]):
        i = int(str(w)[1:]); print("  ", c, w, x.d.min(), x.d.max(), "| days", len(x), "held", int((x.prev_pos != 0).sum()), "sum of gains %.2f%%" % (100 * x.ret.sum()), "|", [q for q, l in per[c][1].items() if i in l])
    print("   all: held", int((g.prev_pos != 0).sum()), "of", int((o.prev_pos != 0).sum()), "held days; sum of gains %.2f%% of %.2f%%" % (100 * g.ret.sum(), 100 * o.ret.sum()))
