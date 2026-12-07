"""Compare coin scaling's proof runs (03_coin_scaling.md, "The proof"), file by file, against master's run.

    VENV_PYTHON live_preparation/coin_scaling_proof/compare.py ROOT

ROOT holds, per folder (v8_12coins, v8_20coins): before (master, the folder as it is), none, off, on (this branch).
1. Off = today: none and off against before: every file identical, except the differences allowed here, each named:
   session.json's start time and commit, summary.md's title (the run's name) (every run); for off only, the run's copy of portfolio.json (it carries the
   block), session.json's added key "coin_scaling", summary.md's portfolio line (the block, off, recorded).
2. On against before: every record identical (the same decisions); each coin's scale = before's x its scalar x the
   factor, on the first scales (the same total, the same records), to rounding; after that the total drifts (the
   positions are bigger), so per USD of the account's total; the targets of the first day likewise; the account's gain.
"""
import filecmp, json, sys
from pathlib import Path
import pandas as pd

root = Path(sys.argv[1])
OURS = Path(__file__).resolve().parents[2] / "trading-bot"
block = json.loads((OURS / "portfolios/v8_20coins_coinscaled/portfolio.json").read_text())["coin_scaling"]
mult = lambda c: block["coin_scalar"].get(c, block["default_scalar"]) * block["correlation_factor"]
files = lambda d: sorted(p.relative_to(d) for p in d.rglob("*") if p.is_file())
out = {}
for folder in ["v8_12coins", "v8_20coins"]:
    base, res = root / folder / "before", {}
    for v in ["none", "off"]:
        d = root / folder / v
        a, b = files(base), files(d)
        differ = [str(f) for f in a if f in b and not filecmp.cmp(base / f, d / f, shallow=False)]
        s0, s1 = (json.loads((x / "session_01/session.json").read_text()) for x in (base, d))
        keys = sorted(k for k in set(s0) | set(s1) if s0.get(k) != s1.get(k))
        allowed_keys = {"commit", "started_utc"} | ({"coin_scaling"} if v == "off" else set())
        allowed_files = {"session_01/session.json", "summary.md"} | ({"portfolio.json"} if v == "off" else set())
        sm0, sm1 = ((x / "summary.md").read_text().splitlines() for x in (base, d))
        lines = [i for i, (x, y) in enumerate(zip(sm0, sm1)) if x != y]
        allowed_lines = {0} | ({2} if v == "off" else set())     # the title; off: the portfolio line
        res[v] = {"files": len(a), "identical": len(a) - len(differ), "differ": differ,
                  "only_before": [str(f) for f in a if f not in b], "only_after": [str(f) for f in b if f not in a],
                  "session.json keys that differ": keys,
                  "summary.md lines that differ": [[x, y] for x, y in zip(sm0, sm1) if x != y],
                  "pass": a == b and set(differ) <= allowed_files and set(keys) <= allowed_keys
                          and len(sm0) == len(sm1) and set(lines) <= allowed_lines}
    on = root / folder / "on"
    rec = [f for f in files(base) if "records" in f.parts]
    s0, s1 = (pd.read_csv(x / "session_01/scales.csv") for x in (base, on))
    m = s0.coin.map(mult)
    first = s0.hour == s0.hour.iloc[0]
    rel = (s1.scale / (s0.scale * m))[first & (s0.scale > 0)]
    per_usd = ((s1.scale / s1.total) / (s0.scale / s0.total * m))[s0.scale > 0]
    c0, c1 = (pd.read_csv(x / "session_01/coins.csv") for x in (base, on))
    day0 = pd.to_datetime(c0.hour) < pd.Timestamp(s0.hour.iloc[0]) + pd.Timedelta(hours=24)
    tgt = (c1.target / (c0.target * c0.coin.map(mult)))[day0 & (c0.target.abs() > 0)]
    a0, a1 = (pd.read_csv(x / "session_01/account.csv").total for x in (base, on))
    onfiles = files(on)
    differ = sorted({str(f) for f in files(base) if f in onfiles and not filecmp.cmp(base / f, on / f, shallow=False)})
    res["on"] = {"records": len(rec), "records identical": int(sum(filecmp.cmp(base / f, on / f, shallow=False) for f in rec)),
                 "files that differ": differ,
                 "first scales: on / (before x scalar x factor), min/max": [float(rel.min()), float(rel.max())],
                 "every scale per USD of total, same ratio, min/max": [float(per_usd.min()), float(per_usd.max())],
                 "first day's targets, same ratio, min/max": [float(tgt.min()), float(tgt.max())],
                 "orders (non-zero) before / on": [int((c0.order != 0).sum()), int((c1.order != 0).sum())],
                 "gain after costs: before / on": [round(a0.iloc[-1] - a0.iloc[0], 2), round(a1.iloc[-1] - a1.iloc[0], 2)]}
    near1 = lambda r: abs(r[0] - 1) < 1e-12 and abs(r[1] - 1) < 1e-12
    res["on"]["pass"] = (res["on"]["records identical"] == len(rec) and set(differ) <= {
        "portfolio.json", "summary.md", "session_01/session.json", "session_01/scales.csv", "session_01/coins.csv",
        "session_01/account.csv"} and near1(res["on"]["first scales: on / (before x scalar x factor), min/max"])
        and near1(res["on"]["every scale per USD of total, same ratio, min/max"])
        and abs(res["on"]["first day's targets, same ratio, min/max"][0] - 1) < 1e-12
        and abs(res["on"]["first day's targets, same ratio, min/max"][1] - 1) < 1e-12)
    out[folder] = res
print(json.dumps(out, indent=1))
