#!/bin/bash
# Đo tốc độ máy quay: xuong/do-may.sh <thư mục tạm> <file kết quả>. Trong hang-doi.txt, số 000 là lượt đo này.
cd "$(dirname "$0")/.."; T=$1; mkdir -p "$T"; exec >"$2" 2>&1
lscpu | grep -E "Model name|^CPU\(s\)|Thread|MHz|L3|NUMA node\(s\)"; grep -o -m1 -E "avx512f|avx2" /proc/cpuinfo | sort -u | tr '\n' ' '; uptime
printf '#include <stdio.h>\nint main(){double a=1;for(long i=0;i<1500000000L;i++)a=a*1.0000001+1e-9;printf("%%g\\n",a);}' > "$T/a.c"; gcc -O2 "$T/a.c" -o "$T/a" && for n in 1 2 4; do s=$(date +%s%N); for k in $(seq $n); do "$T/a" >/dev/null & done; wait; echo "tính thuần $n luồng: $((($(date +%s%N)-s)/1000000)) ms"; done
python3 xuong/dich.py phim/tap-046 "$T" >/dev/null
thu() { "$CHROME" --version; node xuong/do-may.mjs "$T/phim.json" 3,10,20; for n in 1 2 4; do rm -rf "$T/k"; node xuong/quay.mjs "$T/phim.json" "$T/k" --canh 0-3 --luong $n | tail -1 | sed "s/^/$n luồng: /"; done; }
export CHROME=${CHROME:-/usr/bin/google-chrome}; thu
[ -n "${CHROME2:-}" ] && CHROME=$CHROME2 thu
