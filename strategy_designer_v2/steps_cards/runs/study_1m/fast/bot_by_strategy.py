"""The bot's replay strategy by strategy (asked by dig `calm`): the two positions files of bot_positions.py and bot_positions_late.py, not summed over strategies.
  STUDY_CACHE=DIR VENV_PYTHON bot_by_strategy.py -> bot_by_strategy_to_2021.csv.gz (spot), bot_by_strategy_from_2022.csv.gz (joined prices), bot_held_by_window.json
Columns: day, coin, strategy (its short name in the replay), bar, held, gross, traded, all WEIGHTED by the replay; rows where nothing is held nor traded are left out.
bot_held_by_window.json: for each 4-month window, its first day and {strategy: weight}: who the replay held, chosen on the windows before it. What that list does NOT remove:
every strategy of the pool was confirmed on all years, 2022 to 2025 included. Why this can't leak: it splits finished records; nothing is chosen."""
import gzip, json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import pandas as pd, replay_days as rd, traded as T
HERE = Path(__file__).parent
if __name__ == "__main__":
    jr, bt, jo = rd.jr, rd.bt, T.jo; held = {int(k): v for k, v in json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"].items()}
    W = json.loads((rd.STEPS / "04_backtest/windows/research_2016.json").read_text()); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])})
    old = {k: v for k, v in held.items() if k < 18}; new = {k: v for k, v in held.items() if k >= 18}; J = {x: jo.OUT / f"{jo.name(x)}.csv.gz" for x, _, _ in jo.jobs()}; out = {"to_2021": [], "from_2022": []}; who = {}
    with ProcessPoolExecutor(3) as ex: D = dict(ex.map(rd.one, sorted({h for v in old.values() for h in v}), chunksize=2))
    N = {x: pd.read_csv(f, parse_dates=["day"]).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]] for x, f in J.items()}; name = lambda h: jo.name(h)
    for k, hs in {**old, **new}.items():
        w = jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls); a, z = W[k]["test"]["start"], W[k]["test"]["end"]; S, o = (D, "to_2021") if k < 18 else (N, "from_2022"); who[k] = {"from": a, "to": z, "weights": {name(h): round(float(v), 6) for h, v in w.items()}}
        for h, v in w.items():
            if h not in S: print("no days for", name(h), "in window", k); continue
            x = S[h]; x.index = x.index.set_names(["day", "coin"]); d = x.index.get_level_values(0); x = x[(d >= a) & (d <= z)].fillna(0) * v; x.columns = ["r", "held", "traded"]; out[o].append(x.assign(bar=jr.ROWS[h]["bar"], strategy=name(h)).reset_index())
    full = {name(h): h for v in held.values() for h in v}
    for o, ref in (("to_2021", "bot_positions_to_2021.csv.gz"), ("from_2022", "bot_positions_from_2022.csv.gz")):
        x = pd.concat(out[o]); x["coin"] = x.coin.str.removesuffix("USD"); x["gross"] = x.r + x.traded * x.coin.map({c: bt.engine_cost(c) for c in x.coin.unique()})
        a = x.groupby(["day", "coin", "bar"])[["held", "gross", "traded"]].sum(); b = pd.read_csv(HERE / ref, parse_dates=["day"]).set_index(["day", "coin", "bar"])[["held", "gross", "traded"]]; g = (a.reindex(b.index).fillna(0) - b).abs().max().max(); assert g < 1e-5 and len(a) == len(b), (o, g, len(a), len(b))
        x = x[(x.held != 0) | (x.traded != 0) | (x.gross != 0)]; f = HERE / f"bot_by_strategy_{o}.csv.gz"; x[["day", "coin", "strategy", "bar", "held", "gross", "traded"]].to_csv(f, index=False, float_format="%.5g"); print(o, len(x), x.strategy.nunique(), "strategies, largest gap to the summed file", g, f.stat().st_size // 1000, "kB")
    (HERE / "bot_held_by_window.json").write_text(json.dumps({"names": full, "windows": who}, indent=0) + "\n")
