#!/bin/bash
# usage: qc.sh file -> prints durations + LUFS, writes /tmp/cs_<base>.jpg
f=$1; b=$(basename $f .mp4)
d=$(ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 $f | tr '\n' ' ')
l=$(ffmpeg -i $f -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | tail -1 | awk '{print $2}')
ffmpeg -v error -i $f -vf "fps=1/5,scale=180:-1,tile=8x3" -frames:v 1 -y /tmp/cs_$b.jpg
echo "$b | $d | LUFS $l"
