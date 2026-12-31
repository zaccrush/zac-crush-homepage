#!/bin/bash
cd /home/claude/t
sort -t$'\t' -k3 -nr hau.tsv | awk -F'\t' '$1!~/INTERVIEW|JOURNEY/ && $3>85000000' | while IFS=$'\t' read n i s; do ./scan2.sh $n $i </dev/null; done
