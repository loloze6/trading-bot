"""The strategies whose missing 2025-26 days the author has now run: their days against my own engine run on the bot's 24 coins.   CACHE=DIR TWO=DIR_of_later_two VENV_PYTHON -W ignore two_mended.py    -> two_mended.json
Theirs on Binance's perpetual prices, mine on the bot's joined ones: the days must look alike, not be equal. Written before: MENDED if, strategy by strategy, turnover is within a quarter of mine and the days' book goes with mine at 0.8 or more; the holed strategies are set beside three that never had a hole, as a measure of what the two price series do by themselves.
Why this can't leak: finished days to 2026-08-31, compared."""
import json, os; from pathlib import Path
import pandas as pd
C = Path(os.environ["CACHE"]); W2 = Path(os.environ["TWO"]); A = pd.read_csv(W2 / "tables/by_strategy_bot.csv.gz", parse_dates=["day"]); A["coin"] = A.coin.str.replace("1000", ""); A = A[A.day >= "2025-01-02"]; O = {}
for k, h in [(x, "mended") for x in ("1368b9691ccb", "ac4f19e93ef6", "af0a2b52ce62", "af06c487fc3d", "9aed89ffe373", "61d18dd60d57", "f980f359d250")] + [(x, "never holed") for x in ("9247d8858559", "cb9e472d5d4b", "beed1e120a65")]:
    m = pd.read_pickle(C / "two" / f"{k}.days.pkl"); m["coin"] = m.coin.str.removesuffix("USD"); m["day"] = pd.to_datetime(m.day); m = m[m.day >= "2025-01-02"].set_index(["day", "coin"])[["ret", "prev_pos", "turn"]].fillna(0); a = A[A.strategy == k].set_index(["day", "coin"])[["ret", "prev_pos", "turn"]].reindex(m.index).fillna(0); r = {"": h}
    for y in (2025, 2026):
        i = m.index.get_level_values(0).year == y; b = [z.ret[i].groupby("day").mean() for z in (a, m)]; r[str(y)] = {"turnover theirs of mine": round(float(a.turn[i].sum() / m.turn[i].sum()), 2), "days' book together": round(float(b[0].corr(b[1])), 2), "engine's net, % a year on a coin: theirs, mine": [round(36500 * float(z.mean()), 1) for z in b]}
    O[k] = r
Path(__file__).with_name("two_mended.json").write_text(json.dumps(O, indent=1) + "\n")
for k, r in O.items(): print(k, r[""], *[f"{y}: {json.dumps(list(r[y].values()))}" for y in ("2025", "2026")])
