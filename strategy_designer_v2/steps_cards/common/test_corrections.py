"""Corrected data (common/data_use.md, section 3): a window whose rows changed over its span is found; rows added after
it are not a correction; a listed idea is a candidate again until its record is a new one."""
import hashlib, json, sys
from pathlib import Path

import pandas as pd

import corrections as C

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "orchestration" / "select_next" / "helper"))
import select_next as S  # noqa: E402


def bars(n, start="2022-01-01", bump=None):
    t = pd.date_range(start, periods=n, freq="D")
    c = [100.0 + i for i in range(n)]
    if bump is not None:
        c[bump] += 1.0
    return pd.DataFrame({"timestamp": t, "open": c, "high": c, "low": c, "close": c, "volume": [1.0] * n})


def write_file(data, df):
    data.mkdir(parents=True, exist_ok=True)
    df.assign(timestamp=df.timestamp.dt.strftime("%Y-%m-%d %H:%M:%S")).to_csv(data / "kraken_XUSD_1d.csv", index=False)


def record(root, run, rid, df, start, end):
    """A step 4 record of one window, its manifest's digest made as the bot makes it (run_artifact.data_sha256)."""
    span = df[(df.timestamp >= pd.Timestamp(start)) & (df.timestamp <= pd.Timestamp(end))]
    d = root / "04_backtest" / run / "backtests" / rid
    (d / "XUSD" / "w1").mkdir(parents=True, exist_ok=True)
    (d / "run.md").write_text(f"# {rid}\n")
    (d / "XUSD" / "w1" / "manifest.json").write_text(json.dumps({"data": {
        "symbols": ["XUSD"], "timeframe": "86400s", "start": start, "end": end, "bar_count": len(span),
        "data_sha256": hashlib.sha256(pd.util.hash_pandas_object(span[C.COLUMNS], index=False).values.tobytes()).hexdigest()}}))
    v = root / "05_verification" / run / "verdicts" / rid
    v.mkdir(parents=True, exist_ok=True)
    (v / "result.json").write_text(json.dumps({"status": "inconclusive"}))
    p = root / "03_test_plan" / run / "plans"
    p.mkdir(parents=True, exist_ok=True)
    (p / f"{rid}.md").write_text(f"---\nidea: {rid[:-3]}\noutcome: plan\n---\n")
    i = root / "02_ideation" / run / "ideas"
    i.mkdir(parents=True, exist_ok=True)
    (i / f"{rid[:-3]}.md").write_text("---\nbrief: 003_b\ninstruments: X\nbar: 1d\nperiod: p\n---\nIdea: one\nConsequence: c.\n")
    return d


def test_a_correction_is_found_and_an_extension_is_not(tmp_path):
    data, run = tmp_path / "data", "x_run"
    rec = record(tmp_path, run, "003-01_a_1d", bars(100), "2022-01-10", "2022-03-01")
    write_file(data, bars(200))                                       # extended after the span: no correction
    assert C.check(run, tmp_path, data) == {}
    write_file(data, bars(200, bump=150))                             # a change after the span: none either
    assert C.check(run, tmp_path, data) == {}
    write_file(data, bars(200, bump=20))                              # a value inside the span changed
    found = C.check(run, tmp_path, data)
    assert found["003-01_a"]["windows"] == [["XUSD", "w1", "the same bars, other values"]]
    write_file(data, bars(200).drop(index=30))                         # a bar inside the span gone
    assert C.check(run, tmp_path, data)["003-01_a"]["windows"][0][2] == "50 bars today over its span, 51 read"
    assert found["003-01_a"]["record_sha"] == C.record_sha(rec)


def test_a_listed_idea_is_a_candidate_again_until_tested_again(tmp_path, monkeypatch):
    data, run = tmp_path / "data", "y_run"
    rec = record(tmp_path, run, "003-01_a_1d", bars(100), "2022-01-10", "2022-03-01")
    monkeypatch.setattr(S, "records", lambda root=None: {})
    assert [r["status"] for r in S.rank(run, tmp_path)] == ["tested"]
    write_file(data, bars(200, bump=20))
    C.write(run, tmp_path, data)
    assert C.to_test_again(run, tmp_path) == {"003-01_a": "003-01_a_1d"}
    assert [r["status"] for r in S.rank(run, tmp_path)] == ["candidate"]
    (rec / "run.md").write_text("# a new record\n")                    # tested again: a new run.md
    assert C.to_test_again(run, tmp_path) == {}
    assert [r["status"] for r in S.rank(run, tmp_path)] == ["tested"]
