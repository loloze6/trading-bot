"""Data 2026, 16 coins: the checks of the 26 changed files. ARGS: SCRATCH (holds sha_before.txt, pre2026_before.txt,
coverage_before.yaml). Prints, and writes checks.json next to this script:
- every data file outside the 26 and coverage.yaml: sha256 equal before and after;
- the 26 files: their rows before 2026 equal (sha256 of those rows), the 2026 rows counted;
- coverage.yaml: lines removed (must be 0) and added;
- rows inside the holdout, counted with the ingest's own bounds (no date printed);
- the 10 extended coins: quality of the 2026 hours, and the 2026 hours aggregated to days against the daily file."""
import sys, json, hashlib, difflib, datetime as dt
from pathlib import Path
import pandas as pd
sys.path.insert(0, "/home/user/trading-bot/trading-bot/tools"); sys.path.insert(0, "/home/user/trading-bot/trading-bot")
import derive_kraken_bars as d
from ingest_kraken_archive import _holdout_bounds
DATA = Path("/home/user/trading-bot/trading-bot/local_data")
S = Path(sys.argv[1])
TEN = "AAVE ADA AVAX DOGE INJ NEAR ONDO SUI TAO TRX".split()
SIX = "BTC ETH LTC XMR XRP ZEC".split()
CHANGED = {f"kraken_{c}USD_1h.csv" for c in TEN} | {f"kraken_{c}USD_{r}.csv" for c in TEN + SIX for r in ("4h",)}
F = "%Y-%m-%d %H:%M:%S"
out = {}
before = dict(l.split()[::-1] for l in (S / "sha_before.txt").read_text().splitlines())
same, diff = 0, []
for f, h in before.items():
    name = f[2:]
    if name in CHANGED or name == "coverage.yaml":
        continue
    if hashlib.sha256((DATA / name).read_bytes()).hexdigest() == h:
        same += 1
    else:
        diff.append(name)
out["other_files"] = {"identical": same, "differ": diff}
print(f"other data files: {same} identical, {len(diff)} differ {diff}")
pre = {l.split()[0]: l.split()[1] for l in (S / "pre2026_before.txt").read_text().splitlines()}
out["changed"] = {}
for name in sorted(pre):
    lines = (DATA / name).read_text().splitlines(keepends=True)
    h = hashlib.sha256("".join(l for l in lines if not l.startswith("2026")).encode()).hexdigest()[:16]
    n26 = sum(l.startswith("2026") for l in lines)
    out["changed"][name] = {"rows_before_2026_equal": h == pre[name], "rows_2026": n26, "last": lines[-1][:19]}
    print(f"{name}: rows before 2026 {'equal' if h == pre[name] else 'DIFFER'}; 2026 rows {n26}; last {lines[-1][:19]}")
a = (S / "coverage_before.yaml").read_text().splitlines(); b = (DATA / "coverage.yaml").read_text().splitlines()
dl = [l for l in difflib.ndiff(a, b) if l[:2] in ("- ", "+ ")]
out["coverage"] = {"removed": sum(l.startswith("- ") for l in dl), "added": sum(l.startswith("+ ") for l in dl)}
print("coverage.yaml:", out["coverage"])
lo, hi = _holdout_bounds()
out["seal"] = {}
for name in sorted(CHANGED):
    t = pd.to_datetime(pd.read_csv(DATA / name, usecols=["timestamp"])["timestamp"])
    out["seal"][name] = int(((t >= lo) & (t < hi)).sum())
print("rows inside the seal, all 26 files:", sum(out["seal"].values()))
print("| coin | 2026 hours | missing hours in 2026 | largest hole (hours, from) | high > 3x close or low < close/3 | close moves > 50% | 2026 days vs daily file: common / OHLC differ / volume differ / trades differ |")
print("|---|---|---|---|---|---|---|")
out["ten"] = {}
for c in TEN:
    rows = d.read(DATA / f"kraken_{c}USD_1h.csv")
    r26 = [r for r in rows if r[0] >= "2026"]
    span = [rows[rows.index(r26[0]) - 1]] + r26
    ts = [dt.datetime.strptime(r[0], F) for r in span]
    gaps = [(int((y - x).total_seconds() // 3600) - 1, x) for x, y in zip(ts, ts[1:]) if y - x > dt.timedelta(hours=1)]
    miss = sum(g for g, _ in gaps); big = max(gaps, default=(0, None))
    wild = [r[0] for r in r26 if float(r[2]) > 3 * float(r[4]) or float(r[3]) < float(r[4]) / 3]
    jumps = [y[0] for x, y in zip(span, span[1:]) if abs(float(y[4]) / float(x[4]) - 1) > 0.5]
    der = {r[0]: r for r in d.aggregate(rows, 24, dt.date.fromisoformat(rows[-1][0][:10]))}
    daily = {r[0]: r for r in d.read(DATA / f"kraken_{c}USD_1d.csv")}
    both = sorted(x for x in set(der) & set(daily) if x >= "2026")
    ohlc = [x for x in both if any(float(p) != float(q) for p, q in zip(der[x][1:5], daily[x][1:5]))]
    vol = [x for x in both if abs(float(der[x][5]) - float(daily[x][5])) > 1e-9 * max(1.0, abs(float(daily[x][5])))]
    trd = [x for x in both if int(der[x][8]) != int(daily[x][8] or 0)]
    o = {"hours_2026": len(r26), "missing_2026": miss, "largest_hole": [big[0], big[1] and f"{big[1]:%Y-%m-%d %H:%M}"],
         "wild": wild[:3], "wild_n": len(wild), "jumps": jumps[:3], "jumps_n": len(jumps),
         "days_2026": len(both), "only_hourly_2026": len([x for x in der if x >= "2026" and x not in daily]),
         "ohlc_differ": len(ohlc), "ohlc_first": ohlc[:5], "volume_differ": len(vol), "trades_differ": len(trd)}
    out["ten"][c] = o
    print(f"| {c} | {len(r26):,} | {miss} | {big[0]} ({o['largest_hole'][1]}) | {len(wild)} {' '.join(w[:13] for w in wild[:3])} | "
          f"{len(jumps)} {' '.join(w[:13] for w in jumps[:3])} | {len(both)} / {len(ohlc)} / {len(vol)} / {len(trd)} |")
json.dump(out, open(Path(__file__).parent / "checks.json", "w"), indent=1)
