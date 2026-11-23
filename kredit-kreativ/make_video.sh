#!/usr/bin/env bash
# 9:16 видео-креатив: фото (баяу зум) + мөлдір қабаттар (video.html) + дауыс.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build out
node render.js video.html build
node render.js creatives.html out

DUR=27.5
# қабат: файл, басталуы, аяқталуы (дауыстың уақыт белгілері бойынша)
ffmpeg -v error -y \
  -loop 1 -i src/photo.jpg \
  -loop 1 -i build/v1.png -loop 1 -i build/v2.png -loop 1 -i build/v3.png \
  -loop 1 -i build/v4.png -loop 1 -i build/v5.png -loop 1 -i build/v6.png \
  -i src/voice.wav \
  -filter_complex "\
[0]scale=2160:3840,zoompan=z='1+0.10*on/825':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=825:s=1080x1920:fps=30[bg];\
[1]format=rgba,fade=in:st=0.0:d=0.2:alpha=1[o1];\
[2]format=rgba,fade=in:st=4.8:d=0.2:alpha=1[o2];\
[3]format=rgba,fade=in:st=9.4:d=0.2:alpha=1[o3];\
[4]format=rgba,fade=in:st=12.9:d=0.2:alpha=1[o4];\
[5]format=rgba,fade=in:st=19.2:d=0.2:alpha=1[o5];\
[6]format=rgba,fade=in:st=24.1:d=0.3:alpha=1[o6];\
[bg][o1]overlay=enable='between(t,0,4.8)'[a1];\
[a1][o2]overlay=enable='between(t,4.8,9.4)'[a2];\
[a2][o3]overlay=enable='between(t,9.4,12.9)'[a3];\
[a3][o4]overlay=enable='between(t,12.9,19.2)'[a4];\
[a4][o5]overlay=enable='between(t,19.2,24.1)'[a5];\
[a5][o6]overlay=enable='gte(t,24.1)',format=yuv420p[v]" \
  -map "[v]" -map 7:a -t "$DUR" -r 30 \
  -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 160k -movflags +faststart \
  out/video-9x16.mp4
echo out/video-9x16.mp4
