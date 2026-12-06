"""Run component_values.py for every v8 config x non-final coin, in both trees."""
import json, subprocess, sys, datetime
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
S = Path("/tmp/claude-0/s/324548152971/scratchpad")
MERGED, MASTER = Path("/home/user/trading-bot"), S / "master_wt"
PF = MERGED / "trading-bot/portfolios/v8_20coins"
FINAL = {"XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB"}
p = json.loads((PF / "portfolio.json").read_text())
coins = [c for c in p["coins"] if c.replace("USD", "") not in FINAL]
wins = json.loads((MERGED / "strategy_designer_v2/steps_cards/04_backtest/windows/research_2016.json").read_text())
w1, wlast = wins[0]["test"]["start"], wins[-1]["test"]["end"]
REQ = {}  # merged tree's required_bars (>= master's for every config, measured)
for line in sys.stdin:
    k, v = line.split(); REQ[k] = int(v)
IV = {"1h": 3600, "4h": 14400, "1d": 86400}
jobs = []
for s in p["strategies"]:
    cfg = PF / s["config"]; bar = s["bar"]
    start = (datetime.datetime.fromisoformat(w1) - datetime.timedelta(seconds=2 * REQ[cfg.name] * IV[bar])).date()
    for c in coins:
        data = MERGED / f"trading-bot/local_data/kraken_{c}_{bar}.csv"
        for tag, tree in (("merged", MERGED), ("master", MASTER)):
            out = S / f"proof2/out/{tag}__{(cfg.stem[-40:] if cfg.stem.startswith("011-01") else cfg.stem[:40])}__{c}.npz"
            if out.exists(): continue
            jobs.append((tree, [str(S / "venv/bin/python"), "-W", "ignore", str(S / "proof2/component_values.py"),
                                str(cfg), bar, str(data), str(start), wlast, str(out)]))
jobs.sort(key=lambda j: "1h" not in j[1][5])   # long ones first
def run(j):
    r = subprocess.run(j[1], cwd=j[0] / "trading-bot", capture_output=True, text=True)
    print(r.returncode, r.stdout.strip(), r.stderr.strip()[-300:], flush=True)
with ThreadPoolExecutor(int(sys.argv[1])) as ex:
    list(ex.map(run, jobs))
print("DONE", len(jobs))
