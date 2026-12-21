"""Improvement 2's proof (record: runs/NIGHT_20261217_DATA_MAP_RUN.md): funding counted as a cost, on the venue's
own funding file, at any bar size.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/funding_cost_proof.py TREE OFF_DIR OUT

For the same fixed cases and windows as proof_same_files.py (v8 strategies on 1h, 4h and 1d bars), it runs step 4's
engine wrapper once more with the protocol's `model_funding: true` (what venue_resolver writes when cost_model.yaml's
perp.funding.modeled is true), and compares each window with the run without it (OFF_DIR: proof_same_files.py's
`after` folder of the same tree). Per window: the return without and with funding (points), their difference (the funding
paid, in points of the window's first value), and the same funding summed by hand from the run without it (by_hand),
so the engine's charge is checked against an independent sum. Writes OUT/funding_cost_proof.json.

Why this cannot leak: it runs finished configs on dates already used; no decision reads its output.
"""
import json, subprocess, sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from proof_same_files import CASES, protocol  # noqa: E402


def run(python, tree, config, symbol, bar, out):
    out.mkdir(parents=True, exist_ok=True)
    proto = protocol(python, tree, symbol, bar)
    proto["model_funding"] = True
    (out / "protocol.json").write_text(json.dumps(proto))
    r = subprocess.run([python, "run_protocol.py", str(config), str(out / "protocol.json"), "--out-dir",
                        str(out / "out"), "--legacy-verdict-retired", "--trades-file-in-out-dir"],
                       cwd=tree / "trading-bot" / "backtest", capture_output=True, text=True, timeout=3 * 3600)
    (out / "log.txt").write_text(r.stdout + r.stderr)
    return r.returncode


def windows(folder):
    """{window label: run folder} from a protocol output."""
    summ = json.loads((folder / "protocol_summary.json").read_text())
    out = {}
    for r in summ.get("results", []):
        hits = [p for p in folder.rglob("metrics.json") if r["run_id"] in str(p)]
        if hits:
            out[r["window"]] = hits[0].parent
    return out


def total_return(run_dir):
    """The window's return in points: the last value after its rebalance over the first value."""
    ps = pd.read_csv(run_dir / "portfolio_states.csv")
    return round(100.0 * (float(ps["postRebalance_total_value"].iloc[-1]) / float(ps["total_portfolio_value"].iloc[0])
                          - 1.0), 4)


def by_hand(off_run, symbol, bar_seconds, data_dir):
    """The funding the run without it would have paid, in points of its first value, summed by hand: each bar's
    position value held into the bar (the previous bar's allocation after its rebalance x its value, moved by the
    price) x the venue's per-hour rates carried hour by hour over the bar, each bar's payment grown by the book's own
    return from that bar to the end (a payment made early is capital that no longer compounds: the end values differ
    by the payments compounded, not by their plain sum)."""
    ps = pd.read_csv(off_run / "portfolio_states.csv", parse_dates=["timestamp"])
    f = pd.read_csv(Path(data_dir) / f"krakenfutures_{symbol}_funding_1h.csv", parse_dates=["timestamp"])
    hourly = f.dropna(subset=["funding_rate"]).set_index("timestamp")["funding_rate"].resample("1h").ffill()
    v0 = float(ps["total_portfolio_value"].iloc[0])
    v_end = float(ps["postRebalance_total_value"].iloc[-1])
    paid = 0.0
    for i in range(1, len(ps)):
        prev, cur = ps.iloc[i - 1], ps.iloc[i]
        notional = float(prev["postRebalance_current_allocation"]) * float(prev["postRebalance_total_value"]) \
            * float(cur["close"]) / float(prev["close"])
        if notional == 0.0:
            continue
        t = pd.Timestamp(cur["timestamp"])
        hours = hourly[(hourly.index >= t) & (hourly.index < t + pd.Timedelta(seconds=bar_seconds))]
        paid += notional * float(hours.sum()) * v_end / float(cur["total_portfolio_value"])
    return round(100.0 * paid / v0, 4)


BAR_SECONDS = {"1h": 3600, "4h": 14400, "1d": 86400}


def main():
    tree, off, out = (Path(x).resolve() for x in sys.argv[1:4])
    python = sys.executable
    rows = []
    for name, config, symbol, bar in CASES:
        slug = name.replace(" ", "_")
        case_out = out / slug
        if "--compare-only" not in sys.argv:
            code = run(python, tree, config, symbol, bar, case_out)
            if code:
                rows.append({"case": name, "error": (case_out / "log.txt").read_text()[-600:]})
                continue
        on_w, off_w = windows(case_out / "out"), windows(off / slug / "out")
        for w in sorted(on_w):
            r_on, r_off = total_return(on_w[w]), total_return(off_w[w])
            rows.append({"case": name, "window": w, "return_off_pts": r_off, "return_on_pts": r_on,
                         "funding_paid_pts": round(r_off - r_on, 4),
                         "by_hand_pts": by_hand(off_w[w], symbol, BAR_SECONDS[bar],
                                                tree / "trading-bot" / "local_data")})
    (out / "funding_cost_proof.json").write_text(json.dumps(rows, indent=1))
    print(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
