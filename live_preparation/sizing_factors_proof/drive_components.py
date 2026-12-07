"""Part 1's proof (the research helper brought to master): every component value of v8_20coins' 15 configs on the
14 non-final coins, bar by bar, master's code against the merged code, the same bar files. It runs E26's script
unchanged (strategy_designer_v2/steps_cards/runs/master_merge_e26/proof2/component_values.py) in both trees.

    VENV_PYTHON drive_components.py MASTER_TREE MERGED_TREE OUT_DIR WORKERS
"""
import json, subprocess, sys, datetime, zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
MASTER, MERGED, OUT, N = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4])
SCRIPT = MERGED / "strategy_designer_v2/steps_cards/runs/master_merge_e26/proof2/component_values.py"
PF = MERGED / "trading-bot/portfolios/v8_20coins"
FINAL = {"XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB"}
p = json.loads((PF / "portfolio.json").read_text())
coins = [c for c in p["coins"] if c.replace("USD", "") not in FINAL]
wins = json.loads((MERGED / "strategy_designer_v2/steps_cards/04_backtest/windows/research_2016.json").read_text())
w1, wlast = wins[0]["test"]["start"], wins[-1]["test"]["end"]
sys.path.insert(0, str(MERGED / "trading-bot"))
import logging; logging.disable(logging.CRITICAL)
from strategies.main_strategy import AdvancedStrategy
IV = {"1h": 3600, "4h": 14400, "1d": 86400}
jobs = []
for s in p["strategies"]:
    cfg, bar = PF / s["config"], s["bar"]
    req = AdvancedStrategy(config_path=str(cfg), candle_interval_seconds=IV[bar]).required_bars
    start = (datetime.datetime.fromisoformat(w1) - datetime.timedelta(seconds=2 * req * IV[bar])).date()
    for c in coins:
        data = MERGED / f"trading-bot/local_data/kraken_{c}_{bar}.csv"
        for tag, tree in (("merged", MERGED), ("master", MASTER)):
            out = OUT / f"{tag}__{cfg.stem[:12]}{zlib.crc32(cfg.stem.encode()):08x}__{c}.npz"
            if not out.exists():
                jobs.append((tree, [sys.executable, "-W", "ignore", str(SCRIPT), str(cfg), bar, str(data), str(start),
                                    wlast, str(out)]))
jobs.sort(key=lambda j: "1h" not in j[1][5])   # long ones first
def run(j):
    r = subprocess.run(j[1], cwd=j[0] / "trading-bot", capture_output=True, text=True)
    print(r.returncode, r.stdout.strip(), r.stderr.strip()[-300:], flush=True)
with ThreadPoolExecutor(N) as ex:
    list(ex.map(run, jobs))
print("DONE", len(jobs))
