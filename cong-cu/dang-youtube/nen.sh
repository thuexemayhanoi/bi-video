#!/bin/bash
# nen.sh "075 52819313597" ... : lấy 8 phần đã quay trên GitHub, nối, nén AV1, cắt gói 3.780.000 byte
cd /home/claude/bi-dai; X=/home/claude/thuexemayhanoi/bi-video
goi(){ local n=$1; mkdir -p g/$n; rm -f g/$n/*; split -b 3780000 -d -a 3 nen/$n.mp4 g/$n/B$n.; echo "[[\"$n\",0,$(stat -c %s nen/$n.mp4),\"$(sha256sum nen/$n.mp4 | cut -c1-64)\"]]" > g/$n/B$n.man; echo "$(date +%H:%M) XONG $n $(stat -c %s nen/$n.mp4) goi=$(ls g/$n | wc -l) $(ffprobe -v error -show_entries format=duration -of csv=p=0 nen/$n.mp4) seo=$(python3 -c "import json;print(json.load(open('$X/phim-dai/phim-$n/seo.json'))['dai_giay'])")"; }
[ "$1" = goi ] && { goi $2; exit; }
for p in "$@"; do set -- $p; n=$1; [ -f g/$n/B$n.man ] && continue; T=dung/n-$n; rm -rf $T; mkdir -p $T
 gh run download $2 -R thuexemayhanoi/bi-video -n tam-$n -D $T || { echo "$n lỗi tải"; continue; }; for i in 1 2 3 4 5 6 7 8; do gh run download $2 -R thuexemayhanoi/bi-video -n phan-$n-$i -D $T/phan || echo "$n thiếu $i"; done
 python3 $X/xuong/dai/ghep.py $T noi $T/phim.mp4 $T/phan/phan-*.mp4 && rm -rf $T/phan && ffmpeg -v error -y -i $T/phim.mp4 -map 0:v:0 -map 0:a:0 -c:v libsvtav1 -preset 9 -crf 48 -g 240 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 160k -ar 48000 -movflags +faststart -metadata comment="Giong doc AI" nen/$n.mp4 2>$T/loi.txt </dev/null && goi $n && rm -rf $T
done; echo HET
