"""Quality of the 9 new hourly files: per coin, first/last hour, rows, missing hours, holes, largest hole,
wild prints (high > 3x close or low < close/3), hour-to-hour close moves > 50%; and each file's daily aggregation
(derive_kraken_bars.aggregate, 24h) against its daily file on the common days. Also the 2026 archive rows of the
full archive (Jan-Sep) against what the extend tool wrote from the quarterly archives."""
import csv, sys, json, datetime as dt
from pathlib import Path
DATA = Path("/home/user/trading-bot/trading-bot/local_data")
sys.path.insert(0, "/home/user/trading-bot/trading-bot/tools"); sys.path.insert(0, "/home/user/trading-bot/trading-bot")
import derive_kraken_bars as d
MEM = Path(sys.argv[1]) if len(sys.argv) > 1 else None
COINS = "ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE".split()
F = "%Y-%m-%d %H:%M:%S"
out = {}
print("| coin | first hour | last hour | rows | missing hours | holes | largest hole (hours, from) | high > 3x close or low < close/3 | close-to-close moves > 50% |")
print("|---|---|---|---|---|---|---|---|---|")
for c in COINS:
    rows = d.read(DATA / f"kraken_{c}USD_1h.csv")
    ts = [dt.datetime.strptime(r[0], F) for r in rows]
    gaps = [(int((b - a).total_seconds() // 3600) - 1, a) for a, b in zip(ts, ts[1:]) if b - a > dt.timedelta(hours=1)]
    miss = sum(g for g, _ in gaps)
    big = max(gaps, default=(0, None))
    wild = [r[0] for r in rows if float(r[2]) > 3 * float(r[4]) or float(r[3]) < float(r[4]) / 3]
    jumps = [b[0] for a, b in zip(rows, rows[1:]) if abs(float(b[4]) / float(a[4]) - 1) > 0.5]
    print(f"| {c} | {rows[0][0][:16]} | {rows[-1][0][:16]} | {len(rows):,} | {miss:,} ({100*miss/(len(rows)+miss):.2f} %) | {len(gaps):,} | "
          f"{big[0]} ({big[1]:%Y-%m-%d %H:%M}) | {len(wild)} {' '.join(w[:13] for w in wild[:3])} | {len(jumps)} {' '.join(w[:13] for w in jumps[:3])} |")
    # daily comparison on the common days
    last = rows[-1][0][:10]
    der = {r[0]: r for r in d.aggregate(rows, 24, dt.date.fromisoformat(last))}
    daily = {r[0]: r for r in d.read(DATA / f"kraken_{c}USD_1d.csv")}
    both = sorted(set(der) & set(daily))
    ohlc = [x for x in both if any(float(a) != float(b) for a, b in zip(der[x][1:5], daily[x][1:5]))]
    vol = [x for x in both if abs(float(der[x][5]) - float(daily[x][5])) > 1e-9 * max(1.0, abs(float(daily[x][5])))]
    trd = [x for x in both if int(der[x][8]) != int(daily[x][8] or 0)]
    o = {"days": len(both), "only_hourly": len(set(der) - set(daily)), "only_daily_in_span": len([x for x in daily if both and both[0] <= x <= both[-1] and x not in der]),
         "ohlc_differ": len(ohlc), "ohlc_first": ohlc[:5], "volume_differ": len(vol), "trades_differ": len(trd),
         "ohlc_differ_2026": len([x for x in ohlc if x >= "2026"]), "volume_differ_2026": len([x for x in vol if x >= "2026"]),
         "max_close_rel_diff": max((abs(float(der[x][4]) / float(daily[x][4]) - 1) for x in both), default=0)}
    # full archive's 2026 rows vs the file
    if MEM:
        arch = {int(r[0]): r for r in csv.reader((MEM / f"{c}USD_60.csv").open()) if int(r[0]) >= 1767225600}
        mine = {int(dt.datetime.strptime(r[0], F).replace(tzinfo=dt.timezone.utc).timestamp()): r for r in rows}
        common = [t for t in arch if t in mine]
        diff = [t for t in common if any(float(arch[t][i]) != float(mine[t][i]) for i in range(1, 5)) or int(arch[t][6]) != int(mine[t][8])]
        o["full_archive_2026"] = {"hours": len(arch), "in_file": len(common), "differ": len(diff), "only_archive": len(set(arch) - set(mine)),
                                  "only_file_jan_sep": len([t for t in mine if 1767225600 <= t < 1790812800 and t not in arch])}
    out[c] = o
print()
for c, o in out.items():
    print(c, json.dumps(o))
json.dump(out, open(Path(__file__).parent.parent / "quality.json", "w"), indent=1)
