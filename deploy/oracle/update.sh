#!/usr/bin/env bash
# Pull the latest book/code from GitHub and restart the bot.  Run on the VM.
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
cd "${APP_DIR:-$HOME/aetheon}"
git pull --ff-only
uv sync --no-dev
sudo systemctl restart aethon-bot
sleep 2
sudo systemctl --no-pager status aethon-bot | head -8
