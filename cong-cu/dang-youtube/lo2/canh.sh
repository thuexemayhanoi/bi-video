#!/bin/bash
# canh.sh : đọc lo2.txt (số phim, mã lượt). Có bản nén sẵn (nen-N) thì tải về; chưa có mà đủ 8 phần quay thì tự nối và nén tại máy. Xong thì cắt gói g/N. Chạy tới khi hết phim hoặc 110 phút
cd /home/claude/bi-dai; R=thuexemayhanoi/bi-video; H=$((SECONDS+6600)); touch canh.log
while [ $SECONDS -lt $H ]; do
 while read -r n id; do [ -n "$id" ] || continue; [ -f g/$n/B$n.man ] && continue; [ -f g/$n/xong ] && continue; [ -d dung/n-$n ] && continue
  A=$(gh api "repos/$R/actions/runs/$id/artifacts?per_page=100" --jq '.artifacts[].name' 2>/dev/null)
  if echo "$A" | grep -qx nen-$n; then rm -rf ra/$n tam/t-$n; mkdir -p tam/t-$n; gh run download $id -R $R -n nen-$n -D tam/t-$n && mv tam/t-$n ra/$n && mv ra/$n/$n.mp4 nen/$n.mp4 && ./nen.sh goi $n >> canh.log
  elif [ $id -lt 52940000000 ] && [ $(echo "$A" | grep -c "^phan-$n-") = 8 ] && ! pgrep -x ffmpeg >/dev/null; then ./nen.sh "$n $id" >> canh.log 2>&1; fi
 done < lo2.txt; sleep 25; done; echo "$(date +%H:%M) canh.sh dừng" >> canh.log
