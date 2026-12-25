#!/bin/bash
# Толық құрастыру. Керек: ffmpeg, node+playwright, pip install piper-tts, Inter шрифті
set -e; cd "$(dirname "$0")"; mkdir -p out model
B=https://huggingface.co/rhasspy/piper-voices/resolve/main/kk/kk_KZ/issai/high/kk_KZ-issai-high.onnx
[ -f model/k.onnx ] || { curl -sfL -o model/k.onnx $B; curl -sfL -o model/k.onnx.json $B.json; }
${PY:-python3} audio.py; node render.js
mux(){ ffmpeg -y -loglevel error -f concat -i out/list.txt -i out/$1.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 -ac 2 -c:a aac -b:a 192k -shortest -movflags +faststart out/$2.mp4; }
mux voice granitdent_02_POV_dauyspen & a=$!; mux novoice granitdent_02_POV_dauyssyz & b=$!; wait $a; wait $b
