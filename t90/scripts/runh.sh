#!/bin/bash
cd /home/claude/t
sort -t$'\t' -k3 -nr hau.tsv | head -34 | while IFS=$'\t' read n i s; do ./scan2.sh $n $i </dev/null; [ -f tr/$n.txt ] || python3 tr.py $n; done
