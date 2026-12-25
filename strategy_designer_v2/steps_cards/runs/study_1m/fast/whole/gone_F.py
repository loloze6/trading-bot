"""Which old coin-days are gone from part F's new records, and in which window. Reads only the 25 common coins (coins.common_record_coins())."""
import os, sys; os.environ["PRICE_SERIES"] = "spot"; from pathlib import Path; import pandas as pd
H = Path(__file__).resolve().parent; S = H.parents[3]; sys.path[:0] = [str(S / p) for p in ("orchestration/common_record/helper", "../../live_preparation/coin_choice/helper", "common")]
import common_record as cr, backtest as bt, coins as cn
C = cn.common_record_coins()
for r in pd.read_csv(H / "F.csv").itertuples():
    run, rid = r.key.split("__", 1); o = bt.book_days(cr.folders(run, S)["backtests"] / rid, C); n = pd.read_csv(H / f"days/F/{r.name}.csv.gz"); o["d"] = o.day.dt.strftime("%Y-%m-%d"); o["c"] = o.coin.str.removesuffix("USD"); m = o.merge(n[["day", "coin"]].rename(columns={"day": "d", "coin": "c"}).drop_duplicates().assign(k=1), on=["d", "c"], how="left"); g = m[m.k.isna()]
    print(r.name, r.bar, len(g), g.groupby(["c", "window"]).size().to_dict(), g.d.min(), g.d.max())
