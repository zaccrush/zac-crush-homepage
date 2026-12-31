#!/bin/sh
# get.sh NAME ID
cd /home/claude/t/dl; curl -sS -L -C - --retry 3 -o "$1" "https://drive.usercontent.google.com/download?id=$2&export=download&confirm=t"; echo "$1 $(stat -c %s "$1") $(head -c 12 "$1" | tr -cd '[:print:]')"
