#!/bin/bash
# keeps the recorder running (one copy); after a container restart: STUDY_CACHE=/root/study_cache for s in stream stream2; do setsid nohup limits/live/keep.sh $s & done; for s in stream3 stream4; do COINS=SOL setsid nohup limits/live/keep.sh $s & done
cd "$(dirname "$0")"; export STREAM=${1:-stream}; exec 9>"$STUDY_CACHE/keep_$STREAM.lock"; flock -n 9 || exit 0
while true; do /root/venv/bin/python record.py >> "$STUDY_CACHE/record_$STREAM.log" 2>&1 9>&-; sleep 2; done
