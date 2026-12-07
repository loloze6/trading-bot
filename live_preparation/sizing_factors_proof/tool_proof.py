"""Part 2's proof (the live tool fills the sizing factors): v8 on v8_20coins' 20 coins.

    VENV_PYTHON live_preparation/sizing_factors_proof/tool_proof.py SCRATCH_DIR

1. `--no-coin-scaling`: portfolio.json byte-identical to portfolios/v8_20coins/portfolio.json, every config identical.
2. The default call: the block, the size and sizing_source equal `sizing.py v8 --coins <the 20>` run directly (its
   printed JSON); size = 0.40 / (2 x its worst fall) to the rounding of the fall; portfolios/v8_20coins_sized/ is that
   output (same bytes, apart from the helper's commit if run from another commit); the bot loads it.
"""
import filecmp, json, subprocess, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
BOT, PY = REPO / "trading-bot", sys.executable
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
v20 = BOT / "portfolios/v8_20coins"
coins = ",".join(c[:-3] for c in json.loads((v20 / "portfolio.json").read_text())["coins"])
tool = [PY, str(BOT / "live/tools/portfolio_from_research.py"), "v8", "--coins", coins, "--out"]
for name, extra in (("nocs", ["--no-coin-scaling"]), ("sized", [])):
    if not (out / name).exists():
        subprocess.run(tool + [str(out / name)] + extra, check=True, cwd=BOT)
direct = json.loads(subprocess.run([PY, str(REPO / "strategy_designer_v2/steps_cards/orchestration/combine/helper/sizing.py"),
                                    "v8", "--coins", coins], check=True, capture_output=True, text=True).stdout)
same_dir = lambda a, b: sorted(p.name for p in a.iterdir()) == sorted(p.name for p in b.iterdir()) and all(
    filecmp.cmp(a / n.name, b / n.name, shallow=False) for n in a.iterdir())
doc = json.loads((out / "sized/portfolio.json").read_text())
b = doc["coin_scaling"]
committed = json.loads((BOT / "portfolios/v8_20coins_sized/portfolio.json").read_text())
sys.path.insert(0, str(BOT))
from live import portfolio as pf
p = pf.load(out / "sized/portfolio.json")
m = [p.multiplier(c) for c in p.coins]
res = {
 "1. no-coin-scaling: portfolio.json byte-identical": (out / "nocs/portfolio.json").read_bytes() == (v20 / "portfolio.json").read_bytes(),
 "1. no-coin-scaling: configs identical": same_dir(out / "nocs/strategies", v20 / "strategies"),
 "2. coin_scalar == coin_factor": b["coin_scalar"] == direct["coin_factor"],
 "2. default_scalar == default_coin_factor": b["default_scalar"] == direct["default_coin_factor"],
 "2. correlation_factor equal": b["correlation_factor"] == direct["correlation_factor"],
 "2. daily_target == reference_daily_vol": b["daily_target"] == direct["reference_daily_vol"],
 "2. measured_on equal": b["measured_on"] == direct["measured_on"], "2. on": b["on"] is True,
 "2. size == max_drawdown_factor": doc["size"] == direct["max_drawdown_factor"],
 "2. size, 0.40 / (2 x the printed worst fall)": [doc["size"], round(0.40 / (2 * direct["worst_fall_at_the_factors"]), 6)],
 "2. sizing_source": doc["sizing_source"],
 "2. the rest of the file == v8_20coins": {k: v for k, v in doc.items() if k not in ("coin_scaling", "size", "sizing_source")}
                                         == json.loads((v20 / "portfolio.json").read_text()),
 "2. configs identical to v8_20coins": same_dir(out / "sized/strategies", v20 / "strategies"),
 "2. portfolios/v8_20coins_sized == this output, but the helper's commit": dict(committed, sizing_source=None) == dict(doc, sizing_source=None)
     and same_dir(BOT / "portfolios/v8_20coins_sized/strategies", out / "sized/strategies"),
 "coins_without_record": direct["coins_without_record"],
 "the bot loads it: size, on, multiplier min/max/mean": [p.size, p.coin_scaling.on, round(min(m), 4), round(max(m), 4), round(sum(m) / len(m), 4)],
}
print(json.dumps(res, indent=1))
