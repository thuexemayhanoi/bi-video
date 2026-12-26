#!/bin/bash
# Kiểm một tập đã ghép: xuong/kiem.sh <số tập 3 chữ số> <file mp4> <ảnh bảng kiểm.jpg>
# In thông số, độ lớn âm thanh, khung đen/đứng hình, phụ đề; vẽ bảng 47 khung lấy từ chính file MP4 kèm ảnh bìa.
set -e; i=$1; f=$2; cd "$(dirname "$0")/.."
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of csv=p=0 "$f" | tr '\n' ' '; echo
ffmpeg -hide_banner -nostats -i "$f" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):" | tail -2 | tr '\n' ' '; echo
ffmpeg -hide_banner -nostats -i "$f" -an -vf "scale=180:-2,blackdetect=d=0.3:pix_th=0.05,freezedetect=n=0.0005:d=1.2" -f null - 2>&1 | grep -E "black_start|freeze_start" | head -5 || true
python3 - "$i" "$f" "$3" <<'P'
import sys, cv2, re, numpy as np, json
i, f, ra = sys.argv[1:]; s = open(f'phim/tap-{i}/phu-de.srt', encoding='utf8').read(); g = lambda t: sum(float(x) * k for x, k in zip(re.split('[:,]', t), (3600, 60, 1, .001)))
C = [(g(a), g(b)) for a, b in re.findall(r'([\d:,]+) --> ([\d:,]+)', s)]; c = cv2.VideoCapture(f); n = c.get(7) / c.get(5)
print('phụ đề', len(C), 'câu, ngắn nhất', round(min(b - a for a, b in C), 2), 'chồng', sum(C[k][1] > C[k + 1][0] + .001 for k in range(len(C) - 1)), 'câu cuối hết ở', C[-1][1], '/', round(n, 1))
L = []
for k in range(47):
    c.set(cv2.CAP_PROP_POS_MSEC, (k + .5) / 47 * n * 1000); ok, a = c.read(); L.append(cv2.resize(a, (200, 356), interpolation=3))
b = cv2.imread(f'phim/tap-{i}/thumbnail.jpg'); L.append(cv2.resize(b, (200, 356), interpolation=3)); cv2.imwrite(ra, np.vstack([np.hstack(L[q:q + 12]) for q in range(0, 48, 12)]), [1, 88])
print(json.load(open(f'phim/tap-{i}/seo.json', encoding='utf8')).get('tieu_de'))
P
