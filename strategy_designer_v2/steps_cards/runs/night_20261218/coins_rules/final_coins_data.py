"""Task 1 of session E (night of 2026-12-18): the data of each coin of a final group, as the final test will read it.

  VENV_PYTHON final_coins_data.py ICP,CVX,QNT,MANA [XLM,SOL,DASH,UNI,LINK,FET,SHIB]

For each coin and each bar file (1d, 1h, 4h): rows, first and last bar, the longest hole inside the research windows
it can be used in, its source (coverage.yaml); then the coin-windows the final test can use (common/data_use.md,
section 3, `coins.left_out`, with the regime detector's warm-up: the least a plan naming a full regime asks), for the
daily file and for the hourly file. The second group, when given, is counted the same way (to scale the engine time).
Why this cannot leak: it reads the files' timestamps only, no price; nothing here is a decision of any strategy.
"""
import json, sys
from pathlib import Path
import yaml

STEPS = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(STEPS / "common"))
import coins  # noqa: E402

PY = sys.executable
cov = yaml.safe_load((coins.DATA / "coverage.yaml").read_text())
cov = cov.get("files", cov)
windows = json.loads(coins.WINDOWS.read_text())
warm = coins.detector_warmup(PY)


def describe(group):
    out = {}
    for c in group:
        row = {}
        days = coins.dates(c)
        for bar in ("1d", "1h", "4h"):
            f = coins.DATA / f"kraken_{c}USD_{bar}.csv"
            if not f.exists():
                row[bar] = None
                continue
            lines = f.read_text().splitlines()[1:]
            src = [r.get("source", "")[:90] for r in cov.get(f.name, [])]
            per = coins.bar_periods(c, bar) if bar != "1d" else None
            used = [w for w in windows if coins.left_out(c, w["test"]["start"], w["test"]["end"], days=days,
                                                          warmup_seconds=warm, bar=bar, bars=per) is None]
            bdays = sorted({__import__("datetime").date.fromisoformat(l[:10]) for l in lines})
            holes = max([coins.longest_hole(bdays, w["test"]["start"], w["test"]["end"]) for w in used] or [0])
            row[bar] = {"rows": len(lines), "first": lines[0][:19], "last": lines[-1][:19], "source": src,
                        "windows_used": len(used), "first_window": used[0]["label"] if used else None,
                        "longest_hole_days_in_used_windows": holes}
        out[c] = row
    return out


if __name__ == "__main__":
    res = {"warmup_days": warm // 86400, "groups": {}}
    for g in sys.argv[1:]:
        res["groups"][g] = describe(g.split(","))
    print(json.dumps(res, indent=1))
