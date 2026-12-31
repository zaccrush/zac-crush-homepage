#!/bin/bash
cd /home/claude/t; n=$1
[ -f cs/$n.jpg ] && exit 0
[ -s dl/$n.mov ] || ./get.sh $n.mov $2
f=dl/$n.mov; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f) || { echo "BAD $n"; rm -f $f; exit 1; }
ffmpeg -v error -y -i $f -map 0:a:0 -c:a flac au/$n.flac </dev/null
ffmpeg -v error -y -i au/$n.flac -ac 1 -ar 16000 -af highpass=f=120,afftdn=nr=12 wav/$n.wav </dev/null
iv=$(python3 -c "print(max(3,round($d/54)))")
ffmpeg -v error -y -skip_frame nokey -i $f -vf "fps=1/$iv,scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:0,drawtext=text='%{eif\:t\:d}':fontcolor=yellow:fontsize=26:x=6:y=4,tile=6x10" -frames:v 1 -q:v 4 cs/$n.jpg </dev/null
echo "OK $n $d every $iv"; [ "$3" = keep ] || rm -f $f
