"""Does the strategy the replay holds most ("first up day in a fall, sold": 074-01.b1.d2, held in 23 of 24 windows) hang on midnight? On its own rule and the bot's own engine.
  VENV_PYTHON midnight.py      -> midnight.json
Asked by the study session (2026-12-24). It named the noon files (../../noon/): they hold 2022 on only, which this direction does not read. So: the strategy unchanged, every research window to
2021-12-31, the 25 coins, Kraken spot's hours made into days that close at 00, 06, 12 and 18 h UTC, in a private copy of the code outside git (shared code untouched).
RULES, written before any result: 9.5 bps on what is traded, equal shares over the coins of the day, no funding (it only sells short: at most a gain left out). HANGS ON MIDNIGHT if the average Sharpe
of the three other clocks is under half of midnight's; HOLDS if at least 0.6 of it (the study's own measure in finding 18); between: not decided. Proof: at midnight it must give the committed
record's own coin-days. A measure of a known strategy, no variant. Expected: hangs, my simple version fell from t 1.6 to 0.2.
Why this can't leak: a day of any clock is used from its close; finished plan; no price after 2021-12-31 is in the folder."""
import json, os, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
import bot_at_the_time as B
REAL = B.HERE.parents[5] / "trading-bot/local_data"; ROOT = Path.home() / "replica_clock"; B.REP = ROOT; B.RS = ROOT / "strategy_designer_v2/steps_cards"; B.OUT = Path.home() / "clock_out"
K = "night9_fallcalmfade_run__074-01.b1.d2_run-break-fade-steep-slide_1d"
def folder(off):
    import yaml; d = ROOT / "trading-bot/local_data"; d.mkdir(exist_ok=True); cov = {}
    for c in COINS:
        f = REAL / f"kraken_{c}USD_1h.csv"
        if not f.exists(): continue
        h = pd.read_csv(f); cols = list(h.columns); h.index = pd.to_datetime(h.timestamp); h = h[~h.index.duplicated()][:"2021-12-31 23:59"]
        if h.empty: continue
        a = {k: "sum" for k in cols if k not in ("timestamp", "close_time")} | {"open": "first", "high": "max", "low": "min", "close": "last"}; x = h.apply(lambda s: pd.to_numeric(s, errors="coerce") if s.name not in ("timestamp", "close_time") else s).resample("24h", offset=f"{off}h").agg(a).dropna(subset=["close"])
        if off: x = x[x.index + pd.Timedelta("24h") <= pd.Timestamp("2022-01-01")]
        x["number_of_trades"] = x.number_of_trades.astype(int); x["timestamp"] = x.index.strftime("%Y-%m-%d"); x["close_time"] = x.timestamp + " 23:59:59.999"; x[cols].to_csv(d / f"kraken_{c}USD_1d.csv", index=False); cov[f"kraken_{c}USD_1d.csv"] = [{"start": None, "end": "2021-12-31", "source": "Kraken spot hours, for this check", "recorded": "2026-12-24"}]
    (d / "coverage.yaml").write_text(yaml.safe_dump({"files": cov})); return [k.split("_")[1][:-3] for k in cov]
if __name__ == "__main__":
    cr, bt = B.engine(); COINS = cr.coins.common_record_coins(); W = json.loads(cr.WINDOWS.read_text()); ws = [i + 1 for i, w in enumerate(W) if w["test"]["end"] <= "2021-12-31"]; run, i = K.split("__"); plan = B.HERE.parents[3] / f"03_test_plan/{run}/plans/{i}.md"; out, D = {}, {}
    with ThreadPoolExecutor(2) as pool:
        for off in (0, 6, 12, 18):
            have = folder(off); f = B.OUT / f"{B.name(f'{K}{off}')}.csv.gz"; r = (0, 0, []) if f.exists() else B.one({"k": f"{K}{off}", "plan": str(plan), "bar": "1d", "coins": {c: ws for c in have}}, cr, bt, pool, W); d = pd.read_csv(f, parse_dates=["day"]); D[off] = d; ec = d.coin.str[:-3].map({c: bt.engine_cost(c) for c in COINS}); g = d.assign(net=d.ret + d.turn * (ec - 9.5e-4)).groupby("day").net.mean()
            out[f"days closing at {off:02d} h"] = {"sharpe": round(float(g.mean() / g.std() * 365 ** .5), 2), "t": round(float(g.mean() / g.std() * len(g) ** .5), 2), "days": len(g), "coin-days in position": int((d.prev_pos != 0).sum()), "earned per dollar traded, bps": round(1e4 * float((d.ret + d.turn * ec).sum() / d.turn.sum()), 1), "not run": len(r[2])}; print(off, out[f"days closing at {off:02d} h"], flush=True)
    ref = bt.book_days(B.HERE.parents[3] / f"04_backtest/{run}/common/backtests/{i}", COINS); ref = ref[ref.day <= "2021-12-31"]; m = D[0].merge(ref, on=["day", "coin"], suffixes=("", "_r")); out["proof at midnight"] = {"coin-days here, record, shared": [len(D[0]), len(ref), len(m)], "largest gap of return": float((m.ret - m.ret_r).abs().max())}
    s = [out[f"days closing at {o:02d} h"]["sharpe"] for o in (0, 6, 12, 18)]; q = sum(s[1:]) / 3 / s[0] if s[0] > 0 else None; out["the others over midnight"] = None if q is None else round(q, 2); out["reading"] = "midnight itself earns nothing" if q is None else "HANGS ON MIDNIGHT" if q < .5 else "HOLDS" if q >= .6 else "not decided"
    print(json.dumps(out, indent=1)); (B.HERE / "midnight.json").write_text(json.dumps(out, indent=1) + "\n")
