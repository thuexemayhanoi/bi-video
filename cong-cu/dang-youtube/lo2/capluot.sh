#!/bin/bash
# capluot.sh : ghi lại lo2.txt từ danh sách lượt "Phim dai NNN …" mới nhất trên GitHub
cd /home/claude/bi-dai; gh api "repos/thuexemayhanoi/bi-video/actions/runs?branch=phim-dai&per_page=60" --jq '.workflow_runs[]|select(.conclusion!="cancelled" and .conclusion!="failure")|"\(.id) \(.head_commit.message|split("\n")[0])"' | python3 -c "
import sys,re
D={}
for l in sys.stdin:
    i,m=l.strip().split(' ',1)
    if m.startswith('Phim dai ') and int(i)>52932900000:
        for n in re.findall(r'\b\d{3}\b',m.split(':')[0]): D.setdefault(n,i)
T='013 050 079 066 055 004 082 092 035 026 007 084 037 043 027 056 097 062 014 071'.split(); print('\n'.join(f'{n} {D[n]}' for n in T if n in D))" > /tmp/lo2 && [ -s /tmp/lo2 ] && cp /tmp/lo2 lo2.txt; tr '\n' ' ' < lo2.txt; echo; tail -5 canh.log
