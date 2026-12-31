#!/bin/bash
# ghi.sh 082=mã "07/01/2027" : ghi mã video vào repo và đẩy
cd /home/claude/thuexemayhanoi/bi-video; python3 xuong/dai/da-dang.py $1 | tail -1; git add -A; git commit -qm "Lo 2: phim ${1%%=*} da len kenh, hen 15:45 $2"; git pull -q --rebase; git push -q origin HEAD:main 2>&1 | grep -v remote; git log --oneline | head -1
