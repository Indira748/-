#!/bin/bash
# build.sh <видео> — керек: ffmpeg, node+playwright, python (opencv, onnxruntime, numpy). Сток: SOURCES.md -> st/
set -e; mkdir -p f f6 a6 sf m n
[ -d n/node_modules/@fontsource/oswald ] || (cd n; npm i --silent @fontsource/oswald)
[ -f m/rvm.onnx ] || curl -sfL -o m/rvm.onnx https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx
[ -f f/0136.jpg ] || ffmpeg -v error -y -i "$1" -vf "fps=30,scale=1080:1920" -q:v 2 f/%04d.jpg
[ -f f6/0001.jpg ] || ffmpeg -v error -y -ss 4.5 -i "$1" -vf "scale=1080:1920" -q:v 2 f6/%04d.jpg
[ -f a6/0268.png ] || { for k in 0 1 2; do python3 matte6.py $k & done; wait; }
[ -f T_D.npy ] || python3 track6.py
[ -f sf/sky001.jpg ] || {
ffmpeg -v error -y -ss 1 -i st/w2.mp4 -t 1.4 -vf "fps=30,crop=1200:200:900:1280" -q:v 2 sf/sea%03d.jpg
ffmpeg -v error -y -ss 1 -i st/w2.mp4 -t 5.5 -vf "fps=30,crop=3000:1230:400:30,scale=1200:-2" -q:v 2 sf/sky%03d.jpg
ffmpeg -v error -y -ss 3 -i st/fire1.mp4 -t 5.5 -vf "fps=30,scale=960:-2" -q:v 2 sf/fire%03d.jpg
N=https://archive.org/download/Night_Of_The_Living_Dead_raw_HD_WS/NightOfTheLivingDeadRemasteredHD.mp4
[ -f nl/d4174.mkv ] || { mkdir -p nl; for s in 4174 4348; do ffmpeg -v error -y -ss $s -t 64 -i $N -map 0:v:0 -c copy nl/d$s.mkv; done; }
ffmpeg -v error -y -ss 26.62 -i nl/d4174.mkv -t 1.35 -vf "fps=30,crop=iw-40:ih-40" -q:v 2 sf/za%03d.jpg
ffmpeg -v error -y -ss 7.72 -i nl/d4348.mkv -t 1.14 -vf "setpts=1.15*PTS,fps=30,crop=iw-40:ih-40" -q:v 2 sf/zb%03d.jpg; }
[ -f s/end.png ] || node text.js
python3 audio.py & for k in 0 1 2 3; do python3 render.py $k & done; wait
printf "file 'p%d.mp4'\n" 0 1 2 3 > l.txt
ffmpeg -v error -y -f concat -i l.txt -i a.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 44100 -ac 2 -c:a aac -b:a 192k -movflags +faststart mereke_trend.mp4
