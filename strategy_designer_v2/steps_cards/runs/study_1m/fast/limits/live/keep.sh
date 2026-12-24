#!/bin/bash
# keeps the recorder running (one copy); after a container restart: STUDY_CACHE=/root/study_cache setsid nohup limits/live/keep.sh &
cd "$(dirname "$0")"; exec 9>"$STUDY_CACHE/keep.lock"; flock -n 9 || exit 0
while true; do /root/venv/bin/python record.py >> "$STUDY_CACHE/record.log" 2>&1 9>&-; sleep 2; done
