#!/bin/bash
cd /home/claude/t
sort -t$'\t' -k3 -n c88.tsv | awk -F'\t' '$3<3000000000' | while IFS=$'\t' read n i s; do ./scan2.sh $n $i </dev/null; done
sort -t$'\t' -k3 -n hau.tsv | while IFS=$'\t' read n i s; do ./scan2.sh $n $i </dev/null; done
