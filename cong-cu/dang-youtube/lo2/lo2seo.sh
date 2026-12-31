#!/bin/bash
# lo2seo.sh 013 … : chép SRT, bìa, SEO của phim đã dựng vào repo, áp lịch lô 2 (15:45 từ 01/01/2027), soát, đẩy main, in mã bản
X=/home/claude/thuexemayhanoi/bi-video; cd /home/claude/bi-dai; for n in "$@"; do O=dung/n-$n; [ -f $O/seo.json ] || O=ra/$n; cp $O/phu-de.srt $O/thumbnail.jpg $O/seo.json $X/phim-dai/phim-$n/ || echo "$n thiếu tệp"; done
cd $X; python3 xuong/dai/seo-dang.py 2027-01-01 15:45 013 050 079 066 055 004 082 092 035 026 007 084 037 043 027 056 097 062 014 071 | grep -v "chưa dựng"; python3 xuong/dai/soat.py | tail -3; git add -A; git commit -qm "Lo 2: phu de, anh bia, SEO phim $*"; git push -q origin HEAD:main 2>&1 | grep -v remote; git rev-parse HEAD
