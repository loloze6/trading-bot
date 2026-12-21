#!/usr/bin/env bash
#
# Install the trading bot on a fresh Debian 13 host (live_preparation/04_hosting.md, D3 to D9).
# Run ONCE, as root, from the clone the runbook makes (RUNBOOK.md, "The bootstrap"). Safe to run twice: it never
# overwrites a filled file in /etc/trading-bot/, and it does NOT start the bot (the operator does, after the key).
#
#   sudo bash /opt/trading-bot/deploy/trading_bot/install.sh
#
# What it does: packages; UTC clock with network time; the user `bot` (no administrator rights); the code's folders
# and owners; the Python environment from the pinned requirements; the settings files in /etc/trading-bot/; the
# systemd units; the firewall; automatic security updates (never an automatic reboot); the `status` command.
set -euo pipefail

CODE=/opt/trading-bot
BOT_DIR="$CODE/trading-bot"
ETC=/etc/trading-bot
BOT_USER=bot
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"

say() { printf '\n== %s\n' "$*"; }
fail() { printf 'STOP: %s\n' "$*" >&2; exit 1; }

[ "$(id -u)" -eq 0 ] || fail "run as root: sudo bash $0"
[ "$SRC" = "$CODE/deploy/trading_bot" ] || fail "this script must run from the clone at $CODE (it runs from $SRC)"
[ -d "$BOT_DIR" ] || [ -d "$CODE/.git" ] || fail "no clone at $CODE"

say "1/9 Packages"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
# git, venv, firewall, automatic updates, curl (the alert), network time. The pinned Python packages are all
# prebuilt wheels for Python 3.13 (checked 2026-12-04): no compiler needed.
apt-get install -y -qq git python3 python3-venv curl ufw unattended-upgrades ca-certificates systemd-timesyncd

say "2/9 Clock: UTC, synchronised"
timedatectl set-timezone UTC
systemctl enable --now systemd-timesyncd
timedatectl set-ntp true

say "3/9 The user '$BOT_USER' (no administrator rights)"
if id "$BOT_USER" >/dev/null 2>&1; then
    echo "already there"
else
    useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin "$BOT_USER"
fi

say "4/9 The code's folders"
# Every fetch from GitHub (the files below, and each update by `git pull`) uses the read-only deploy key made in the bootstrap.
if [ -f "$ETC/deploy_key" ]; then
    git -C "$CODE" config core.sshCommand "ssh -i $ETC/deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
fi
# One rule: the host holds what the bot needs to run, nothing of the research. That is the bot without its research
# data (trading-bot/local_data/), the recorder module it imports (strategy-research/tools/recorder/, imported by
# data/fetchers/whale_footprint_fetcher.py) and this folder: about 22 MB. The bot's tests that need research data skip
# by themselves on the host (their own skipif).
git -C "$CODE" sparse-checkout set --no-cone \
    '/trading-bot/' '!/trading-bot/local_data/' '/strategy-research/tools/recorder/' '/deploy/'
# The bot (user `bot`) records the code's commit at each start; git refuses a folder owned by another user unless told.
git config --system --get-all safe.directory | grep -qxF "$CODE" || git config --system --add safe.directory "$CODE"
# The code belongs to root (an update is done by the administrator); the bot writes only its run folders and its log.
install -d -o "$BOT_USER" -g "$BOT_USER" -m 0755 "$BOT_DIR/live_runs" "$BOT_DIR/logs"

say "5/9 The Python environment (the pinned requirements)"
[ -x "$CODE/venv/bin/python" ] || python3 -m venv "$CODE/venv"
"$CODE/venv/bin/pip" install --quiet --disable-pip-version-check --no-cache-dir -r "$BOT_DIR/requirements.txt"
"$CODE/venv/bin/python" -c "import ccxt, pandas, numpy, scipy, sklearn, hmmlearn; print('python packages import: ok')"

say "6/9 The settings files in $ETC (a filled file is never overwritten)"
install -d -o root -g root -m 0755 "$ETC"
make_file() {  # make_file NAME MODE GROUP  (content on stdin); creates only when absent, always fixes owner and mode
    local path="$ETC/$1"
    if [ -e "$path" ]; then
        echo "$1: already there, content kept"
    else
        cat > "$path"
        echo "$1: created"
    fi
    chown "root:$3" "$path"
    chmod "$2" "$path"
}
make_file run.env 0644 root <<'EOT'
# The run the service trades (live_preparation/04_hosting.md, D4). A fresh host starts in paper on the final portfolio
# (the live host's own file says live: 06_live.md). A new run: change RUN_NAME (and PORTFOLIO), then
#   sudo systemctl restart trading-bot
# No quotes, no spaces around the = sign.
RUN_NAME=paper_v8_24coins
PORTFOLIO=portfolios/v8_24coins/portfolio.json
MODE=paper
# Live only (live_preparation/06_live.md, L3): with MODE=live, add the line ORDERS=--orders on. Absent: no order is
# ever sent (MODE=live is then refused at start).
EOT
make_file kraken.env 0640 "$BOT_USER" <<'EOT'
# Kraken Futures key (D5): paste the two values after the = signs with nano; never on a command line.
# No quotes, no spaces.
KRAKEN_FUTURES_API_KEY=
KRAKEN_FUTURES_API_SECRET=
EOT
make_file healthcheck.env 0640 "$BOT_USER" <<'EOT'
# The check's address at healthchecks.io (D7), pasted with nano: HC_URL=https://hc-ping.com/...
# No quotes, no spaces.
HC_URL=
# The fall alerts (topic 70): each level and its own check's address, separated by commas, e.g.
# HC_FALL_ALERTS=0.20=https://hc-ping.com/...,0.30=https://hc-ping.com/...,0.40=https://hc-ping.com/...   (empty: none)
HC_FALL_ALERTS=
# The alerts broken and high exposure (live_preparation/06_live.md): each category and its own check's address, e.g.
# HC_ALERTS=broken=https://hc-ping.com/...,high_exposure=https://hc-ping.com/...   (empty: no such alert)
HC_ALERTS=
EOT

say "7/9 The systemd units"
for u in trading-bot.service trading-bot-healthcheck.service trading-bot-healthcheck.timer \
         trading-bot-proof.service trading-bot-proof.timer; do
    install -m 0644 "$SRC/$u" "/etc/systemd/system/$u"
done
systemctl daemon-reload
# The alert's timer runs from now on (it sends nothing while HC_URL is empty). The bot itself is NOT started or enabled
# here: the operator does it after the key (RUNBOOK.md).
systemctl enable --now trading-bot-healthcheck.timer
# The daily replay proof (live_preparation/06_live.md): from now on, every day at 00:20 UTC; nothing to prove while no
# run has started.
systemctl enable --now trading-bot-proof.timer

say "8/9 Firewall: everything in refused except SSH, everything out allowed"
SSH_PORT="$(sshd -T 2>/dev/null | awk '$1 == "port" {print $2; exit}')"
SSH_PORT="${SSH_PORT:-22}"
ufw default deny incoming
ufw default allow outgoing
ufw allow "$SSH_PORT/tcp"
ufw --force enable

say "9/9 Security updates by themselves, reboots never; the status and stop_keep commands"
cat > /etc/apt/apt.conf.d/20auto-upgrades <<'EOT'
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
EOT
cat > /etc/apt/apt.conf.d/52trading-bot-unattended <<'EOT'
// live_preparation/04_hosting.md, D9: a reboot is a start from flat; the operator chooses when.
Unattended-Upgrade::Automatic-Reboot "false";
EOT
ln -sf "$SRC/status.py" /usr/local/bin/status
ln -sf "$SRC/stop_keep.sh" /usr/local/bin/stop_keep

echo
echo "Installed. The bot is NOT started. Next: RUNBOOK.md (the Kraken key, live_check, the alert's address, start)."
