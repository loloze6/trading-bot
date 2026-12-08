#!/usr/bin/env bash
#
# `stop_keep`: stop the bot KEEPING its positions, for a planned change only (live_preparation/06_live.md, cases 1 to 3).
# It marks the run (the file keep_positions in the run folder), then stops the service. The stop that finds the mark
# closes the records as any stop does, sends NO closing order, removes the mark and says "positions kept" in summary.md.
# Then change what is needed and start the service again (RUNBOOK.md, "Stop and keep the positions"): at its first
# hourly cycle the bot trades only the difference between its targets and the positions held; a coin no longer in the
# portfolio is closed then. Any other stop (systemctl stop, a reboot, a crash, the safety stop) closes everything.
#
# Run as root: sudo stop_keep
# Settings (the defaults are the host's; the others exist so it can be tested off the host):
#   RUN_ENV  /etc/trading-bot/run.env   BOT_DIR  /opt/trading-bot/trading-bot   UNIT  trading-bot   BOT_USER  bot
set -euo pipefail

RUN_ENV="${RUN_ENV:-/etc/trading-bot/run.env}"
BOT_DIR="${BOT_DIR:-/opt/trading-bot/trading-bot}"
UNIT="${UNIT:-trading-bot}"
BOT_USER="${BOT_USER:-bot}"

RUN_NAME="$(sed -n 's/^RUN_NAME=//p' "$RUN_ENV" | tail -n 1)"
run_dir="$BOT_DIR/live_runs/$RUN_NAME"
if [ -z "$RUN_NAME" ] || [ ! -d "$run_dir" ]; then
    echo "no run folder for RUN_NAME '$RUN_NAME' ($run_dir): nothing done"
    exit 1
fi
if ! systemctl is-active --quiet "$UNIT"; then
    echo "the bot ($UNIT) is not running: nothing to stop, nothing done"
    exit 1
fi
install -o "$BOT_USER" -g "$BOT_USER" -m 0644 /dev/null "$run_dir/keep_positions"
echo "run $RUN_NAME marked: the stop keeps the positions. Stopping $UNIT (up to 5 minutes)..."
systemctl stop "$UNIT"
if grep -q "positions kept" "$run_dir/summary.md" 2>/dev/null; then
    echo "Stopped, positions kept (summary.md). Make the change, then: sudo systemctl start $UNIT"
else
    echo "WARNING: summary.md does not say the positions were kept (stopped during its warm-up?): check it, and Kraken"
fi
