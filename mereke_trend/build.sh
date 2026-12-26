#!/bin/bash
# build.sh <видео> — керек: ffmpeg, node+playwright, python (opencv, onnxruntime, numpy)
set -e; mkdir -p f a m n
[ -d n/node_modules/@fontsource/oswald ] || (cd n; npm i --silent @fontsource/oswald)
[ -f m/rvm.onnx ] || curl -sfL -o m/rvm.onnx https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx
[ -f f/0136.jpg ] || ffmpeg -v error -y -i "$1" -vf "fps=30,scale=1080:1920" -q:v 2 f/%04d.jpg
[ -f a/0136.png ] || python3 matte.py 1
[ -f s/end.png ] || node text.js
python3 audio.py & for k in 0 1 2 3; do python3 render.py $k & done; wait
printf "file 'p%d.mp4'\n" 0 1 2 3 > l.txt
ffmpeg -v error -y -f concat -i l.txt -i a.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 44100 -ac 2 -c:a aac -b:a 192k -movflags +faststart mereke_trend.mp4
