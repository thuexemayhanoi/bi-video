#!/bin/bash
# phu6.sh <thợ> : quay phụ tại máy cho lô 2 khi máy GitHub nghẽn. Đọc lo2.txt; phim nào có tam-N mà chưa đủ gói thì lấy phần đã có, quay phần thiếu (từ phần 8 lùi về 1), đủ 8 phần thì nối, nén, cắt gói. Chạy tối đa 115 phút
cd /home/claude/bi-dai; R=thuexemayhanoi/bi-video; X=/home/claude/thuexemayhanoi/bi-video; P=$PWD; H=$((SECONDS+6900))
ds(){ gh api "repos/$R/actions/runs/$1/artifacts?per_page=100" --jq '.artifacts[].name' 2>/dev/null; gh api "repos/$R/actions/runs/$1/artifacts?per_page=100&page=2" --jq '.artifacts[].name' 2>/dev/null; }
xongphim(){ [ -f g/$1/B$1.man ]; }
lam(){ local n=$1 L=$2 T=$P/dung/va-$1 A; A=$(ds $L); echo "$A" | grep -qx nen-$n && return 1; echo "$A" | grep -qx tam-$n || return 1; mkdir -p $T/phan
 ( flock 9; [ -f $T/phim.json ] || { gh run download $L -R $R -n tam-$n -D $T && tar xf $T/chu.tar -C $T; } ) 9>dung/khoa-$n
 for i in 8 7 6 5 4 3 2 1; do xongphim $n && return 0; [ -f $T/phan/phan-0$i.mp4 ] && continue; mkdir dung/viec-$n-$i 2>/dev/null || continue
  if ds $L | grep -qx phan-$n-$i; then gh run download $L -R $R -n phan-$n-$i -D $T/phan && echo "$(date +%H:%M) $n phần $i lấy từ GitHub" >> phu6.log; continue; fi
  (cd $X; node xuong/dai/quay.mjs $T --phan $i/8 | tail -1 && python3 xuong/dai/ghep.py $T phan $i/8 $T/tam-$i.mp4) </dev/null >/dev/null 2>&1 && mv $T/tam-$i.mp4 $T/phan/phan-0$i.mp4 && echo "$(date +%H:%M) $n phần $i quay tại chỗ" >> phu6.log || rmdir dung/viec-$n-$i; done
 [ $(ls $T/phan/phan-0*.mp4 2>/dev/null | wc -l) = 8 ] || return 0
 mkdir dung/noi-$n 2>/dev/null || return 0
 python3 $X/xuong/dai/ghep.py $T noi $T/phim.mp4 $T/phan/phan-0*.mp4 >> phu6.log && ffmpeg -v error -y -i $T/phim.mp4 -map 0:v:0 -map 0:a:0 -c:v libsvtav1 -preset 9 -crf 48 -g 240 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 160k -ar 48000 -movflags +faststart -metadata comment="Giong doc AI" nen/$n.mp4 </dev/null 2>/dev/null && ./nen.sh goi $n >> canh.log; }
while [ $SECONDS -lt $H ]; do V=0; while read -r n L; do xongphim $n && continue; [ $L -ge 52940000000 ] || continue; lam $n $L && V=1; done < <(cat lo2.txt); [ $V = 0 ] && sleep 40; sleep 5; done; echo "$(date +%H:%M) HET thợ $1" >> phu6.log
