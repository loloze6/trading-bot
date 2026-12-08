"""The alerts broken and high exposure, proven (live_preparation/06_live.md): deploy/trading_bot/healthcheck.sh run
against a local HTTP server that records every request's path, on a fake bot folder, for each case below.

    python3 live_preparation/06_live/alerts_proof.py

Expected: the liveness request (/live) whenever summary.md is fresh; then, per category in HC_ALERTS, /broken or
/exposure for "success" (no reason listed), .../fail when alerts.json lists a reason; nothing for them when
alerts.json is missing or old, or HC_ALERTS is empty; the fall alerts unchanged beside them (topic 70's own proof,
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


def case(broken=(), exposure=(), alerts=ALERTS, file=True, age_min=0, fall=None, summary_age_min=0):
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
    "alerts.json 100 min old": (case(broken=["x"], age_min=100), ["/live"]),
    "HC_ALERTS empty": (case(broken=["x"], alerts=""), ["/live"]),
    "summary.md 100 min old (the bot silent)": (case(broken=["x"], summary_age_min=100), []),
}
out = {k: {**got, "expected": exp, "pass": got["requests"] == exp and got["exit"] == 0} for k, (got, exp) in expected.items()}
print(json.dumps(out, indent=1))
(Path(__file__).resolve().parent / "alerts_result.json").write_text(json.dumps(out, indent=1) + "\n")
print("ALL PASS" if all(v["pass"] for v in out.values()) else "FAIL")
