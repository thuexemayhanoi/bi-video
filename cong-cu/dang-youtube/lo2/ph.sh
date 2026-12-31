#!/bin/bash
# tiến độ theo phim
R=thuexemayhanoi/bi-video
for id in $(awk '{print $2}' lo2.txt | sort -u | awk '$1>=52940423259'); do for p in 1 2; do gh api "repos/$R/actions/runs/$id/jobs?per_page=100&page=$p" --jq '.jobs[]|[.name,.status]|@tsv' 2>/dev/null; done; done | sed 's/(\([0-9]*\).*)/\1/' | awk -F'\t' '{split($1,a," ");k=a[2]" "a[1];t[k]++;if($2=="completed")d[k]++;if($2=="in_progress")r[k]++} END{for(k in t)print k,d[k]+0"/"t[k],"chay "r[k]+0}' | sort | awk '{b[$1]=b[$1]" "$2"="$3($5>0?"(+"$5")":"")} END{for(k in b)print k,b[k]}' | sort
date +%H:%M
