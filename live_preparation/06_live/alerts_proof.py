"""The alerts broken and high exposure, proven (live_preparation/06_live.md): deploy/trading_bot/healthcheck.sh run
against a local HTTP server that records every request's path, on a fake bot folder, for each case below.

    python3 live_preparation/06_live/alerts_proof.py

Expected: the liveness request (/live) whenever summary.md is fresh; then, per category in HC_ALERTS, /broken or
/exposure for "success" (no reason listed), .../fail when an alerts file lists a reason (alerts.json, the bot's;
alerts_proof.json, the daily replay proof's, counted for its own 25 hours); nothing for a category no recent file
lists, or when HC_ALERTS is empty; the fall alerts unchanged beside them (topic 70's own proof,
live_preparation/leverage_cap_proof/alerts_proof.py, gives its same result file)."""
import http.server, json, os, subprocess, tempfile, threading, time
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "deploy/trading_bot/healthcheck.sh"
seen = []


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        seen.append(self.path)
        self.send_response(200); self.end_headers(); self.wfile.write(b"OK")

    def log_message(self, *a):
        pass


srv = http.server.HTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"
ALERTS = f"broken={base}/broken,high_exposure={base}/exposure"


def case(broken=(), exposure=(), alerts=ALERTS, file=True, age_min=0, fall=None, summary_age_min=0, proof=None,
         proof_age_min=0):
    with tempfile.TemporaryDirectory() as d:
        run = Path(d) / "bot/live_runs/r"
        run.mkdir(parents=True)
        s = run / "summary.md"
        s.write_text("x")
        t = time.time() - summary_age_min * 60
        os.utime(s, (t, t))
        if file:
            f = run / "alerts.json"
            f.write_text(json.dumps({"hour": "h", "broken": list(broken), "high_exposure": list(exposure)}))
            t = time.time() - age_min * 60
            os.utime(f, (t, t))
        if proof is not None:            # the daily replay proof's file: its own max age, 25 hours
            f = run / "alerts_proof.json"
            f.write_text(json.dumps({"hour": "h", "max_age_min": 1500, "broken": list(proof), "high_exposure": []}))
            t = time.time() - proof_age_min * 60
            os.utime(f, (t, t))
        if fall is not None:
            (run / "fall.json").write_text(json.dumps({"hour": "h", "total": 1.0, "highest": 1.0, "fall": fall,
                                                       "stop_fall": 0.4}))
        seen.clear()
        env = dict(os.environ, RUN_NAME="r", HC_URL=f"{base}/live", HC_ALERTS=alerts, BOT_DIR=f"{d}/bot",
                   STATE_DIR=f"{d}/state", HC_FALL_ALERTS=f"0.40={base}/f40" if fall is not None else "")
        r = subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True)
        return {"exit": r.returncode, "requests": list(seen), "said": r.stdout.strip().splitlines()}


expected = {
    "no reason": (case(), ["/live", "/broken", "/exposure"]),
    "broken: not flat after the stop": (case(broken=["not flat after the stop: BTCUSD 0.0077"]),
                                        ["/live", "/broken/fail", "/exposure"]),
    "high exposure: the cap acted": (case(exposure=["the cap acted (factor 0.900)"]),
                                     ["/live", "/broken", "/exposure/fail"]),
    "both": (case(broken=["positions off target for 2 hours"], exposure=["the cap acted"]),
             ["/live", "/broken/fail", "/exposure/fail"]),
    "the safety stop (fall 0.41) and broken": (case(broken=["x"], fall=0.41), ["/live", "/f40/fail", "/broken/fail", "/exposure"]),
    "no alerts.json": (case(file=False), ["/live"]),
    "the daily proof differs, the bot's alerts clean": (case(proof=["replay: session_01 s BTCUSD differs from the engine"]),
                                                        ["/live", "/broken/fail", "/exposure"]),
    "the daily proof differs, 10 hours old (within its 25 h)": (case(proof=["replay: x"], proof_age_min=600),
                                                                ["/live", "/broken/fail", "/exposure"]),
    "the daily proof differs, 26 hours old (ignored)": (case(proof=["replay: x"], proof_age_min=1560),
                                                        ["/live", "/broken", "/exposure"]),
    "the daily proof identical": (case(proof=[]), ["/live", "/broken", "/exposure"]),
    "only the daily proof's file (no alerts.json)": (case(file=False, proof=["replay: x"]), ["/live", "/broken/fail", "/exposure"]),
    "alerts.json 100 min old": (case(broken=["x"], age_min=100), ["/live"]),
    "HC_ALERTS empty": (case(broken=["x"], alerts=""), ["/live"]),
    "summary.md 100 min old (the bot silent)": (case(broken=["x"], summary_age_min=100), []),
}
out = {k: {**got, "expected": exp, "pass": got["requests"] == exp and got["exit"] == 0} for k, (got, exp) in expected.items()}
print(json.dumps(out, indent=1))
(Path(__file__).resolve().parent / "alerts_result.json").write_text(json.dumps(out, indent=1) + "\n")
print("ALL PASS" if all(v["pass"] for v in out.values()) else "FAIL")
