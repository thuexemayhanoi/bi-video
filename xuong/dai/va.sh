#!/bin/bash
# Vá phim đã quay: quay lại riêng những phần có cảnh đổi hình (kịch bản sửa sau khi đọc giọng), giữ nguyên giờ và tiếng, rồi nối.
# va.sh 072 <thư mục tạm có tam-072 đã giải nén chu.tar, phan/phan-01..08.mp4> <phim ra.mp4> [phần phải quay thêm vì sửa thẻ chữ, ví dụ "4"]
set -eo pipefail; N=$1; T=$2; O=$3; THEM=$4; PY=${PY:-python3}; mkdir -p $T/phim-$N $T/uoc; [ -f $T/phim-cu.json ] || cp $T/phim.json $T/phim-cu.json
cp phim-dai/phim-$N/kich-ban.txt $T/phim-$N/; $PY xuong/dai/dich.py $T/phim-$N $T/uoc --uoc | tail -1
D=$($PY - $T <<'P'
import json,sys
T=sys.argv[1]; P=json.load(open(T+'/phim-cu.json')); b=P['canh']; U={}
for c in json.load(open(T+'/uoc/phim.json'))['canh']: U.setdefault(c['dong'],c)
D=[]
for i,x in enumerate(b):
    u=U[x['dong']]
    if json.dumps(x['mon'],sort_keys=True)!=json.dumps(u['mon'],sort_keys=True): D.append(i); x['mon']=u['mon']
json.dump(P,open(T+'/phim.json','w'),ensure_ascii=False)
S=sum(c['khung'] for c in b); c=0; p=set()
for i,x in enumerate(b):
    m=c+x['khung']/2; c+=x['khung']
    if i in D: p.add(min(8,int(m/S*8)+1))
print('đổi hình',[(i,b[i]['dong']) for i in D],file=sys.stderr); print(*sorted(p))
P
)
[ -n "$THEM" ] && node xuong/dai/chu.mjs $T | tail -1
D=$(echo $THEM $D | tr ' ' '\n' | sort -un | tr '\n' ' '); echo "phần quay lại: $D"
for i in $D; do C="node xuong/dai/quay.mjs $T --luong ${LUONG:-4} --phan $i/8"; { timeout 1800 $C || $C; } | tail -1; python3 xuong/dai/ghep.py $T phan $i/8 $T/phan/phan-0$i.mp4; rm -rf $T/khung; done
python3 xuong/dai/ghep.py $T noi $O $T/phan/phan-*.mp4
