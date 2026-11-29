"""B15's reading: one line per strategy of draws/, then the shares by size (runs/B15_RUN.md). Writes reading.csv."""
import csv, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
rows = []
for f in sorted((HERE / "draws").glob("*.json")):
    r = json.loads(f.read_text())
    a, b = r["all25_as_common_record"], r["all25_as_a_run"]
    row = {"key": r["key"], "bar": r["key"].rsplit("_", 1)[-1], "stored_t": round(r["stored"]["t"], 2),
           "stored_coin_windows": r["stored"]["coin_windows"], "rerun_coin_windows": a["coin_windows"],
           "rerun_status": a["status"], "rerun_t": round(a["t"], 2), "as_a_run_status": b["status"],
           "step6": r["stored"]["step6"]}
    for s, ds in r["draws"].items():
        n = len(ds)
        row[f"confirmed_{s}"] = sum(d["status"] == "confirmed" for d in ds)
        row[f"no_verdict_{s}"] = sum(d["status"] == "no verdict" for d in ds)
        # why a draw is not confirmed: the direction check said no, or the measure itself did not confirm
        row[f"direction_no_{s}"] = sum(d.get("direction_agrees") is False for d in ds)
        row[f"median_t_{s}"] = round(sorted(d["t"] for d in ds if d.get("t") is not None)[n // 2], 2)
        row[f"median_coin_windows_{s}"] = sorted(d["coin_windows"] for d in ds)[n // 2]
    rows.append(row)
with open(HERE / "reading.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def share(sel, s):
    return sum(r[f"confirmed_{s}"] for r in sel) / (40 * len(sel)) if sel else float("nan")
real = [r for r in rows if r["rerun_status"] == "confirmed"]
print(len(rows), "strategies;", len(real), "confirmed again on the 25 coins;", sum(r["as_a_run_status"] == "confirmed" for r in real), "of them also as a run")
for name, sel in [("all", real), ("1d", [r for r in real if r["bar"] == "1d"]), ("4h+1h", [r for r in real if r["bar"] != "1d"]),
                  ("t>=4 on 25", [r for r in real if r["rerun_t"] >= 4]), ("t<4 on 25", [r for r in real if r["rerun_t"] < 4]),
                  ("profitable", [r for r in real if r["step6"] == "profitable enough"])]:
    print(f"{name:12} n={len(sel):2}  " + "  ".join(f"{s}: {share(sel, s):.0%}" for s in ("8", "12", "16"))
          + "   strategies confirmed on at least 32 of 40 draws: " + ", ".join(f"{s}: {sum(r[f'confirmed_{s}'] >= 32 for r in sel)}" for s in ("8", "12", "16")))
for r in sorted(rows, key=lambda r: -r["rerun_t"]):
    print(f"{r['bar']:3} t25 {r['rerun_t']:5.2f} {r['rerun_status'][:6]:6} | " + " ".join(f"{r[f'confirmed_{s}']:2}" for s in ("8", "12", "16"))
          + " | dir no " + " ".join(f"{r[f'direction_no_{s}']:2}" for s in ("8", "12", "16")) + " | med t " + " ".join(f"{r[f'median_t_{s}']:5.2f}" for s in ("8", "12", "16"))
          + f" | cw8 {r['median_coin_windows_8']:3} | {r['key'][-42:]}")
