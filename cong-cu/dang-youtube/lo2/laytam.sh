#!/bin/bash
# laytam.sh 050 … : tải SRT, bìa, SEO, nhật ký giọng của phim từ GitHub về ra/N (mã lượt lấy trong lo2.txt)
cd /home/claude/bi-dai; for n in "$@"; do [ -f ra/$n/seo.json ] && continue; id=$(grep "^$n " lo2.txt | cut -d' ' -f2); mkdir -p ra/$n; gh run download $id -R thuexemayhanoi/bi-video -n tam-$n -D ra/$n; done
