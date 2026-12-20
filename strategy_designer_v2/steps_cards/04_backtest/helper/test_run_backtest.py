"""Tests of step 4's helper: when one wrapper call per coin is used, the fallback to one call per window, and the
coins at the same time. The wrapper is replaced by a fake that writes run folders; no engine runs, no data is read."""
import json
import sys
import threading
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_backtest as rb  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
import record_files as rf  # noqa: E402  (a record's per-period files, packed by step 4: common/record_files.py)

WINDOWS = [{"label": f"W{i}", "test": {"start": "s", "end": "e"}} for i in (1, 2, 3)]


@pytest.fixture(autouse=True)
def no_regime_measures(monkeypatch):
    """The runner's tests use made-up bars without the engine's columns: the regime's measures (common/regime.py,
    proven on real records) are left out of them, except in the test that asks for them."""
    monkeypatch.setattr(rb.regime, "record_measures", lambda record, data: None)
    monkeypatch.setattr(rb.regime, "write_record", lambda record, bar, method, data: (0, 0))   # proven in test_regime.py


def test_the_regime_measures_end_run_md_and_are_kept_beside_it(tmp_path, monkeypatch):
    """B23 (common/regime.md, A regime's measures): run.md's last section, and regime_measures.json."""
    m = {"coin_days": 2, "days_in_position": 1, "elements": {"trend": {"states": {"rising": {"share": 1.0, "periods": 1,
         "median_days": 2.0, "mean_days": 2.0, "days_in_position": 1, "mean_return_a_day": 0.01}}, "changes": 0,
         "false_changes": 0, "false_change_share": None}}}
    monkeypatch.setattr(rb.regime, "record_measures", lambda record, data: m)
    text = rb.regime_section(tmp_path)
    assert json.loads((tmp_path / "regime_measures.json").read_text()) == m
    assert "## The regime" in text and "| rising | 100.0 % | 1 | 2.0 | 2.0 | 1 | 1.000 % |" in text


def fake_call(out, windows, run_ids=None, rc=0, summary=True, log="log"):
    """What one wrapper call leaves in its output folder: one run folder per run id, and the summary."""
    run_ids = run_ids or [f"run_{w['label']}" for w in windows]
    for i, rid in enumerate(run_ids):
        d = out / "results" / rid
        d.mkdir(parents=True, exist_ok=True)
        (d / "metrics.json").write_text(json.dumps({"core": {"trade_count": i, "forecast_return_corr_all_bars": 0.1,
                                                              "net_return_pct": 1.0}}))
        (d / "bars.csv").write_text(f"bars of {rid}\n")
    if summary:
        (out / "protocol_summary.json").write_text(json.dumps(
            {"results": [{"window": w["label"], "run_id": rid} for w, rid in zip(windows, run_ids)]}))
    return rc, log, out


# --- coin_runs: when the coin's call can be used -------------------------------------------------------------------

def test_coin_call_used_when_every_window_has_its_own_folder(tmp_path):
    rc, _, out = fake_call(tmp_path, WINDOWS)
    assert rb.coin_runs(rc, out, WINDOWS) == [out / "results" / f"run_W{i}" for i in (1, 2, 3)]


def test_not_used_when_the_call_failed(tmp_path):
    rc, _, out = fake_call(tmp_path, WINDOWS, rc=1)
    assert rb.coin_runs(rc, out, WINDOWS) is None


def test_not_used_when_two_windows_share_a_run_folder(tmp_path):
    # same second, same config hash: one folder for two windows
    rc, _, out = fake_call(tmp_path, WINDOWS, run_ids=["run_a", "run_a", "run_b"])
    assert rb.coin_runs(rc, out, WINDOWS) is None


def test_not_used_without_a_summary(tmp_path):
    rc, _, out = fake_call(tmp_path, WINDOWS, summary=False)
    assert rb.coin_runs(rc, out, WINDOWS) is None


def test_not_used_when_the_summary_lists_other_windows(tmp_path):
    rc, _, out = fake_call(tmp_path, WINDOWS)
    assert rb.coin_runs(rc, out, WINDOWS[:2]) is None          # three folders for two windows
    assert rb.coin_runs(rc, out, list(reversed(WINDOWS))) is None   # another order


def test_not_used_when_a_run_folder_has_no_metrics(tmp_path):
    rc, _, out = fake_call(tmp_path, WINDOWS)
    (out / "results" / "run_W2" / "metrics.json").unlink()
    assert rb.coin_runs(rc, out, WINDOWS) is None


# --- main: the record, with the coin's call and with the fallback --------------------------------------------------

@pytest.fixture
def plan(tmp_path):
    p = tmp_path / "plans" / "001-01_some-idea_1d.md"
    p.parent.mkdir()
    p.write_text("---\ndata-instruments: BTC, ETH\ndata-bar: 1d\ndata-period: fold A\noutcome: plan\n---\nbody\n")
    (p.parent / "001-01_some-idea_1d_config.json").write_text("{}")
    return p


def run_main(monkeypatch, plan, out_root, wrapper):
    calls = []   # (coin, windows) per call; the coins run at the same time, so only each coin's own order is fixed

    def call_protocol(python, config_path, proto, windows, tmp):
        calls.append((proto["symbols"][0], [w["label"] for w in windows]))
        return wrapper(proto["symbols"][0], windows, tmp / "out")

    monkeypatch.setattr(rb, "protocol", lambda python, symbol, bar, folds, windows=None, coin_list=None: {
        "symbols": [symbol], "windows": WINDOWS, "venue": {"label": "Kraken spot"}})
    monkeypatch.setattr(rb, "call_protocol", call_protocol)
    monkeypatch.setattr(sys, "argv", ["run_backtest.py", str(plan), "--python", "py", "--out-root", str(out_root), "--force"])
    rb.main()
    return calls


def test_one_call_per_coin_and_fallback_for_a_coin_whose_call_fails(monkeypatch, plan, tmp_path):
    def wrapper(symbol, windows, out):
        if symbol == "ETHUSD" and any(w["label"] == "W2" for w in windows):
            # the wrapper stops at W2: the coin's call fails, and so does W2 on its own
            return 1, "Traceback\nRuntimeError: No historical data for ETHUSD", out
        return fake_call(out, windows, log=f"log of {symbol} {[w['label'] for w in windows]}")

    out_root = tmp_path / "backtests"
    calls = run_main(monkeypatch, plan, out_root, wrapper)
    assert [w for c, w in calls if c == "BTCUSD"] == [["W1", "W2", "W3"]]
    assert [w for c, w in calls if c == "ETHUSD"] == [["W1", "W2", "W3"], ["W1"], ["W2"], ["W3"]]

    rec = out_root / "001-01_some-idea_1d"
    # BTC: one call; window files per window, the call's files in the call's folder
    for k in (1, 2, 3):
        assert (rec / "BTCUSD" / f"w{k}" / "bars.csv.gz").exists()
        assert rf.exists(rec, f"BTCUSD/w{k}/metrics.json")
        assert not rf.exists(rec, f"BTCUSD/w{k}/engine_log.txt")
    assert rf.read_text(rec, "BTCUSD/fold_A/engine_log.txt") == "log of BTCUSD ['W1', 'W2', 'W3']"
    assert rf.exists(rec, "BTCUSD/fold_A/protocol_summary.json.gz")
    # ETH: one call per window, as before 2026-11-16; nothing left from the failed coin call
    assert sorted(p.name for p in (rec / "ETHUSD").iterdir()) == ["w1", "w3"]
    assert rf.read_text(rec, "ETHUSD/w1/engine_log.txt") == "log of ETHUSD ['W1']"
    assert rf.exists(rec, "ETHUSD/w3/protocol_summary.json.gz")

    run_md = (rec / "run.md").read_text()
    assert "- BTCUSD: 3 of 3 windows run." in run_md
    assert "- ETHUSD: 2 of 3 windows run." in run_md
    assert "- w2 not run: no historical data on the venue." in run_md
    assert (out_root / "INDEX.md").read_text() == (
        "001-01_some-idea_1d: ran: BTCUSD 3/3; ETHUSD 2/3 (1 not run: no historical data on the venue) [1d, fold A]\n")


def test_fallback_when_two_windows_share_a_run_folder(monkeypatch, plan, tmp_path):
    def wrapper(symbol, windows, out):
        if len(windows) > 1:
            return fake_call(out, windows, run_ids=["run_x", "run_x", "run_y"])
        return fake_call(out, windows)

    out_root = tmp_path / "backtests"
    calls = run_main(monkeypatch, plan, out_root, wrapper)
    for coin in ("BTCUSD", "ETHUSD"):
        assert [len(w) for c, w in calls if c == coin] == [3, 1, 1, 1]
    rec = out_root / "001-01_some-idea_1d"
    for coin in ("BTCUSD", "ETHUSD"):
        assert sorted(p.name for p in (rec / coin).iterdir()) == ["w1", "w2", "w3"]
        assert (rec / coin / "w2" / "bars.csv.gz").exists()
    assert "BTCUSD 3/3; ETHUSD 3/3" in (out_root / "INDEX.md").read_text()


# --- the coins at the same time ------------------------------------------------------------------------------------

def test_one_call_per_coin_and_fold_windows_numbered_in_the_folds_order(monkeypatch, plan, tmp_path):
    plan.write_text(plan.read_text().replace("fold A", "folds A, B"))

    def wrapper(symbol, windows, out):
        return fake_call(out, windows, log=f"log of {symbol} {[w['label'] for w in windows]}")

    out_root = tmp_path / "backtests"
    calls = run_main(monkeypatch, plan, out_root, wrapper)
    for coin in ("BTCUSD", "ETHUSD"):
        assert [w for c, w in calls if c == coin] == [["W1", "W2", "W3"], ["W1", "W2", "W3"]]   # fold A, fold B
    rec = out_root / "001-01_some-idea_1d"
    assert rf.folders(rec, "BTCUSD") == ["fold_A", "fold_B", "w1", "w2", "w3", "w4", "w5", "w6"]
    assert rf.exists(rec, "BTCUSD/fold_B/protocol_summary.json.gz")
    assert (rec / "BTCUSD" / "w4" / "bars.csv.gz").exists()
    run_md = (rec / "run.md").read_text()
    assert "- BTCUSD: 6 of 6 windows run." in run_md and "| w6 |" in run_md
    assert "BTCUSD 6/6; ETHUSD 6/6 [1d, folds A, B]" in (out_root / "INDEX.md").read_text()


def test_coins_run_at_the_same_time_up_to_the_cores(monkeypatch, plan, tmp_path):
    plan.write_text(plan.read_text().replace("BTC, ETH", "BTC, ETH, LTC, XMR, XRP, ZEC"))
    monkeypatch.setattr(rb, "cores", lambda: 4)
    running, most = [0], [0]
    lock = threading.Lock()

    def wrapper(symbol, windows, out):
        with lock:
            running[0] += 1
            most[0] = max(most[0], running[0])
        time.sleep(0.05)
        with lock:
            running[0] -= 1
        return fake_call(out, windows)

    run_main(monkeypatch, plan, tmp_path / "backtests", wrapper)
    assert most[0] == 4          # 6 coins, 4 cores: 4 at once, never more


def test_the_record_keeps_the_coins_order_whatever_finishes_first(monkeypatch, plan, tmp_path):
    plan.write_text(plan.read_text().replace("BTC, ETH", "BTC, ETH, LTC"))
    monkeypatch.setattr(rb, "cores", lambda: 3)

    def wrapper(symbol, windows, out):
        time.sleep({"BTCUSD": 0.2, "ETHUSD": 0.1, "LTCUSD": 0.0}[symbol])   # BTC finishes last
        return fake_call(out, windows)

    out_root = tmp_path / "backtests"
    run_main(monkeypatch, plan, out_root, wrapper)
    run_md = (out_root / "001-01_some-idea_1d" / "run.md").read_text()
    assert run_md.index("- BTCUSD:") < run_md.index("- ETHUSD:") < run_md.index("- LTCUSD:")
    assert "BTCUSD 3/3; ETHUSD 3/3; LTCUSD 3/3" in (out_root / "INDEX.md").read_text()


def test_each_call_has_its_own_interim_trades_file(monkeypatch, tmp_path):
    seen = []
    monkeypatch.setattr(rb.subprocess, "run", lambda cmd, **kw: seen.append(cmd) or
                        type("R", (), {"returncode": 0, "stdout": "", "stderr": ""})())
    rb.call_protocol("py", tmp_path / "c.json", {"symbols": ["BTCUSD"]}, WINDOWS, tmp_path)
    assert "--trades-file-in-out-dir" in seen[0]


def test_coins_in_place_of_the_plans(monkeypatch, plan, tmp_path):
    """--coins: the same plan, config and folds on other coins; the record names them, and its rerun check reads them."""
    seen = []
    monkeypatch.setattr(rb, "protocol", lambda python, symbol, bar, folds, windows=None, coin_list=None: seen.append((symbol, folds)) or {
        "symbols": [symbol], "windows": WINDOWS, "venue": {"label": "Kraken spot"}})
    monkeypatch.setattr(rb, "call_protocol", lambda python, config_path, proto, windows, tmp: fake_call(tmp / "out", windows))
    out_root = tmp_path / "backtests"
    monkeypatch.setattr(sys, "argv", ["run_backtest.py", str(plan), "--python", "py", "--out-root", str(out_root),
                                      "--coins", "ADA, SOL"])
    rb.main()
    assert sorted(seen) == [("ADAUSD", ["A"]), ("SOLUSD", ["A"])]
    rec = out_root / "001-01_some-idea_1d"
    assert "- Data: ADA, SOL as ADAUSD, SOLUSD; 1d bars; fold A\n" in (rec / "run.md").read_text()
    assert sorted(p.name for p in rec.iterdir() if p.is_dir()) == ["ADAUSD", "SOLUSD"]
    seen.clear()
    rb.main()                                        # the same coins again: the record is kept
    assert seen == []
    monkeypatch.setattr(sys, "argv", ["run_backtest.py", str(plan), "--python", "py", "--out-root", str(out_root)])
    rb.main()                                        # the plan's own coins: another record, so it runs
    assert sorted(seen) == [("BTCUSD", ["A"]), ("ETHUSD", ["A"])]


def test_data_use_runs_the_runs_coins_on_its_windows_and_leaves_windows_out(monkeypatch, plan, tmp_path):
    """--data-use (common/data_use.md): the run's coins on its windows, whatever the plan names; a coin-window left out
    by section 3 is not run, keeps its number for the others, and is counted in run.md and the index line."""
    wins = [{"label": f"W{i}", "test": {"start": f"20{i:02d}-01-01", "end": f"20{i:02d}-04-30"}} for i in (1, 2, 3, 4)]
    (tmp_path / "wins.json").write_text(json.dumps(wins))
    du = {"version": 2, "research_coins": ["SOL", "ADA"], "windows": str(tmp_path / "wins.json")}
    (tmp_path / "data_use.json").write_text(json.dumps(du))
    reasons = {("ADA", "2001-01-01"): "the coin's history is shorter than the plan's warm-up: 790 days asked",
               ("ADA", "2003-01-01"): "a hole of 2 days"}
    monkeypatch.setattr(rb.coin_rules, "dates", lambda coin: [])
    asked = []
    monkeypatch.setattr(rb.coin_rules, "plan_warmup", lambda python, config, bar: asked.append((python, bar)) or 777)
    monkeypatch.setattr(rb.coin_rules, "left_out", lambda coin, start, end, days=None, warmup_seconds=None, bar=None, bars=None:
                        reasons.get((coin, start)) if warmup_seconds == 777 else "no warm-up given")
    seen = []
    monkeypatch.setattr(rb, "protocol", lambda python, symbol, bar, folds, windows=None, coin_list=None: {
        "symbols": [symbol], "windows": windows, "venue": {"label": "Kraken spot"}})
    monkeypatch.setattr(rb, "call_protocol", lambda python, config_path, proto, windows, tmp: seen.append(
        (proto["symbols"][0], [w["label"] for w in windows])) or fake_call(tmp / "out", windows))
    out_root = tmp_path / "backtests"
    monkeypatch.setattr(sys, "argv", ["run_backtest.py", str(plan), "--python", "py", "--out-root", str(out_root),
                                      "--data-use", str(tmp_path / "data_use.json")])
    rb.main()
    assert sorted(seen) == [("ADAUSD", ["W2", "W4"]), ("SOLUSD", ["W1", "W2", "W3", "W4"])]   # not the plan's BTC, ETH
    rec = out_root / "001-01_some-idea_1d"
    assert rf.folders(rec, "ADAUSD") == ["w2", "w4", "windows"]
    assert json.loads((rec / "data_use.json").read_text()) == du
    run_md = (rec / "run.md").read_text()
    assert "- Data: SOL, ADA as SOLUSD, ADAUSD; 1d bars; windows wins, data use 2\n" in run_md
    assert ("- ADAUSD: 2 of 4 windows run. 2 left out by the data use (common/data_use.md, section 3): "
            "w1 (the coin's history is shorter than the plan's warm-up: 790 days asked); w3 (a hole of 2 days).") in run_md
    assert asked == [("py", "1d")]                   # the plan's warm-up asked once, before any engine call
    assert "| w4 |" in run_md and "| w3 |" not in run_md.split("- ADAUSD:")[1]
    assert (out_root / "INDEX.md").read_text() == (
        "001-01_some-idea_1d: ran: SOLUSD 4/4; ADAUSD 2/4 (2 left out by the data use) [1d, windows wins, data use 2]\n")
    seen.clear()
    rb.main()                                        # the same data use again: the record is kept
    assert seen == []


def test_the_record_ran_when_every_coin_has_a_window_not_run(monkeypatch, plan, tmp_path):
    """A coin with one window not run still ran: the index line says "ran" (found by the first run in data use 2, where
    every coin had a warm-up window not run, and the line said "not run")."""
    def wrapper(symbol, windows, out):
        if any(w["label"] == "W1" for w in windows):
            return 1, "Traceback\nAssertionError: warmup", out
        return fake_call(out, windows)

    out_root = tmp_path / "backtests"
    run_main(monkeypatch, plan, out_root, wrapper)
    assert (out_root / "INDEX.md").read_text().startswith("001-01_some-idea_1d: ran: BTCUSD 2/3 (1 not run: the engine stopped)")
