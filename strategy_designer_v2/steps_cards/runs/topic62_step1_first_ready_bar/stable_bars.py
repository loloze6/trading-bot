"""Topic 62 step 1, second measure (read only): the bars after which every value is stable = for each component its
own periods + the longest window of its standardise op - 1 (not min_periods), and the regime detector's
required periods; fed that many bars before each window, are forecasts identical to the coin's whole history?
Same feeding and same no-leak note as first_ready.py. Run: VENV_PYTHON stable_bars.py -> stable_bars.json"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:1] + ["kraken_BTCUSD", "kraken_AAVEUSD"]
src = (HERE / "first_ready.py").read_text().split("res = []")[0]
exec(compile(src, "first_ready.py", "exec"))


def stable_bars(cfg):
    s = AdvancedStrategy(config_path=str(cfg), candle_interval_seconds=86400)
    conf = json.load(open(cfg))["strategies"]["regimes"]
    n = s.regime_engine.get_required_periods()
    for rname, comps in s.strategy_engine._components.items():
        specs = {c["id"]: c for c in (conf.get(rname) or {}).get("components") or []}
        for cid, comp in comps.items():
            w = max([t["params"].get("window", 1) for t in specs.get(cid, {}).get("transforms", [])
                     + specs.get(cid, {}).get("history_transforms", []) if t.get("op") == "standardise"] or [1])
            n = max(n, comp.get_required_periods() + w - 1)
    return s.required_bars, n


res = []
for label in ("077-01.b1 (choppy agitated)", "074-01.b1.d2 (no regime)", "032-01...d2 (no regime, 228 d)",
              "031-01.g1.g1.g1.g3 (no regime, 770 d)"):
    cfg = find(PLANS[label])
    req, k = stable_bars(cfg)
    for coin in COINS:
        df = bars(coin)
        _, full = feed(cfg, df)
        d = {"windows": 0, "bars_compared": 0, "forecast_differs": 0}
        for S in range(2 * req + 50, len(df) - 30, 180):
            _, part = feed(cfg, df.iloc[S - k:min(len(df), S + 365)])
            part = part[k:]
            d["windows"] += 1
            for a, b in zip(part, full[S:S + len(part)]):
                d["bars_compared"] += 1
                d["forecast_differs"] += (a is None) != (b is None) or (a is not None and abs(a[0] - b[0]) > 1e-9)
        row = {"plan": label, "coin": coin, "required_bars": req, "stable_bars": k, "two_x": 2 * req, **d}
        print(json.dumps(row), flush=True)
        res.append(row)
(HERE / "stable_bars.json").write_text(json.dumps(res, indent=1))
