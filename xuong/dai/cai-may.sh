#!/bin/sh
# Cài FFmpeg, trình duyệt và thư viện cho máy GitHub; ghi đường dẫn vào ~/may.env
set -e
sudo apt-get update -q && sudo apt-get install -yq ffmpeg >/dev/null; pip install -q --break-system-packages numpy opencv-python-headless || pip install -q numpy opencv-python-headless
(cd tai-san/kho && npm install --no-save --no-package-lock --no-audit --no-fund --silent three@0.187.0 @fontsource/baloo-2@6.0.0 @fontsource/be-vietnam-pro@6.0.0)
mkdir -p ~/pw && cd ~/pw && npm init -y >/dev/null && npm i --silent playwright@1.63.0 && npx playwright install --with-deps chromium >/dev/null
echo "export PLAYWRIGHT=$HOME/pw/node_modules/playwright/index.mjs CHROME=$(ls -d $HOME/.cache/ms-playwright/chromium-*/chrome-linux*/chrome | head -1)" > ~/may.env; cat ~/may.env
