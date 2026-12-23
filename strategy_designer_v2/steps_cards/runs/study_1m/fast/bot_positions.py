"""The bot's replay coin by coin, cut at 2021-12-31, for the directions that try a condition on the bot's own bets.  STUDY_CACHE=DIR VENV_PYTHON bot_positions.py -> bot_positions_to_2021.csv.gz
day, coin; bar (the strategies' bar: 1d, 4h, 1h); held = net position at the PREVIOUS day's close, weighted (it earns that day; a condition on it must be known by then); gross = the day's return
before costs on the coin's equal part; traded = share traded that day. The replay without hindsight of v28 (its strategies were still confirmed on all years), spot prices, from 2018-09.
The bot's daily gain = mean over the day's coins of the sum over bars of gross - traded x 9.5 bps x 0.82 - held x funding. No day after 2021 is written."""
import gzip, json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import pandas as pd, fast, replay_days as rd
if __name__ == "__main__":
    jr, bt = rd.jr, rd.bt; held = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; held = {int(k): v for k, v in held.items()}; W = json.loads((rd.STEPS / "04_backtest/windows/research_2016.json").read_text())
    held = {k: v for k, v in held.items() if W[k]["test"]["start"] <= fast.CHOOSE}; names = sorted({h for v in held.values() for h in v}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); out = []
    with ProcessPoolExecutor(3) as ex: D = dict(ex.map(rd.one, names, chunksize=2))
    for k, hs in held.items():
        w = jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls); a, z = W[k]["test"]["start"], min(W[k]["test"]["end"], fast.CHOOSE)
        for h, v in w.items(): x = D[h]; x = x[(x.index.get_level_values(0) >= a) & (x.index.get_level_values(0) <= z)].fillna(0) * v; out.append(x.assign(bar=jr.ROWS[h]["bar"]).reset_index())
    x = pd.concat(out); x.columns = ["day", "coin", "r", "held", "traded", "bar"]; x = x.groupby(["day", "coin", "bar"], as_index=False)[["r", "held", "traded"]].sum(); x["coin"] = x.coin.str.removesuffix("USD"); x["gross"] = x.r + x.traded * x.coin.map({c: bt.engine_cost(c) for c in x.coin.unique()})
    ref = rd.load().r[:fast.CHOOSE]; mine = x.groupby(["day", "coin"]).r.sum(); n = (mine.groupby("day").mean() - ref.groupby(level="day").mean()).abs().max(); assert n < 1e-9, n; assert x.day.max() <= pd.Timestamp(fast.CHOOSE)
    x[["day", "coin", "bar", "held", "gross", "traded"]].to_csv(Path(__file__).with_name("bot_positions_to_2021.csv.gz"), index=False, float_format="%.6g"); print(len(x), x.day.min(), x.day.max(), "largest gap to the replay", n, x.groupby("bar").traded.sum().round(1).to_dict())
