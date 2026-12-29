#!/bin/bash
# Làm trọn một tập từ kịch bản: xuong/lam-mot.sh <số tập 3 chữ số> <thư mục tạm> <thư mục ra>
# Cần: Node + Playwright (PLAYWRIGHT, CHROME), FFmpeg, Python có opencv/numpy/soundfile, bộ đọc cong-cu/vieneu đã cài.
set -euo pipefail; i=$1; cd "$(dirname "$0")/.."; T=$(realpath -m "$2"); R=$(realpath -m "$3"); mkdir -p "$T/khung" "$R"; P=phim/tap-$i; moc() { echo "[$(date +%H:%M:%S)] $*"; }
export VIENEU_DIR=$PWD/cong-cu/vieneu/scripts
moc dịch kịch bản; python3 xuong/dich.py "$P" "$T"
moc đọc giọng; "${VIENEU_TTS_HOME:-$HOME/.vieneu-tts}/venv/bin/python" xuong/doc.py "$T"
# For the last held film stop before expensive picture render if locked voice QA fails.
if [ "$i" = 930 ]; then
  if ! python3 -c 'import json,sys; a=json.load(open(sys.argv[1])); print("Voice gate:",sum(x["dat"] for x in a),"/",len(a)); sys.exit(0 if a and all(x["dat"] for x in a) else 42)' "$T/giong.json"; then
    cp "$T/giong.json" "$T/loi.txt" "$T/phim.json" "$R/"
    printf 'HOLD: voice gate failed; no film rendered\n' > "$R/HOLD.txt"
    exit 42
  fi
fi
moc canh cảnh theo giọng; python3 xuong/dich.py "$P" "$T"
moc quay; node xuong/quay.mjs "$T/phim.json" "$T/khung" --luong "${LUONG:-2}"
moc âm thanh; python3 xuong/am.py "$T"
moc chữ và bìa; node xuong/chu.mjs "$T" "$P/thumbnail.jpg"
ten=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['ten'])" "$T/phim.json"); f="$R/Tập $i - $ten.mp4"
moc ghép; python3 xuong/ghep.py "$T" "$f" 22
moc gắn nút đăng ký; node xuong/nut-dang-ky.mjs "$T/nut"; if python3 xuong/gan-nut.py "$T/phim.json" "$f" "$T/nut" "$T/nut.mp4" | tee "$R/nut.txt"; then mv "$T/nut.mp4" "$f"; else echo "CHƯA CÓ NÚT" | tee "$R/nut.txt"; fi
moc kiểm; bash xuong/kiem.sh "$i" "$f" "$R/kiem.jpg" | tee "$R/kiem.txt"
cp "$P/phu-de.srt" "$P/seo.json" "$P/thumbnail.jpg" "$T/giong.json" "$T/phim.json" "$R/"; moc xong
