#!/bin/bash
# soi.sh 051 [dòng a-b,...] : dịch rồi chụp mỗi cảnh một khung, ghép bảng tam/051/bang-*.jpg (có số dòng)
N=$1; R=/home/claude/thuexemayhanoi/bi-video; T=/home/claude/bi-dai/tam/$N; mkdir -p $T; cd $R
python3 xuong/dai/dich.py phim-dai/phim-$N $T || exit 1
rm -rf $T/xem; node xuong/dai/quay.mjs $T --xem $T/xem --w 560 --h 315 --N 1 ${2:+--dong $2} 2>&1 | tail -12
python3 - $T <<'P'
import sys,glob,json,cv2,numpy as np
T=sys.argv[1]; P=json.load(open(T+'/phim.json')); L=sorted(glob.glob(T+'/xem/*.jpg')); W=260; A=[]
for f in L:
    i=int(f[-7:-4]); a=cv2.resize(cv2.imread(f),(W,146),interpolation=cv2.INTER_AREA); c=P['canh'][i]; t=f"{c['dong']}{'.'+str(round(c['t0'],1)) if c['t0'] else ''} {c['may']['kieu']}"; cv2.rectangle(a,(0,0),(len(t)*9+6,17),(0,0,0),-1); cv2.putText(a,t,(3,13),0,.4,(255,255,255),1,16); A.append(a)
n=7; k=0
import os
for g in glob.glob(T+'/bang-*.jpg'): os.remove(g)
for s in range(0,len(A),91):
    B=A[s:s+91]; B+= [np.zeros_like(A[0])]*((-len(B))%n); cv2.imwrite(f'{T}/bang-{k}.jpg',np.vstack([np.hstack(B[i:i+n]) for i in range(0,len(B),n)]),[1,82]); k+=1
print(len(A),'khung',k,'bảng')
P
