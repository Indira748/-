#!/bin/bash
# Usage: ./build.sh <source.mov>   → salut_aktau_reklama.mp4 (1080x1920, 30fps, ~25.5s)
# Музыка: python3 make_music.py music.wav (немесе дайын salut_music.mp3)
set -e
V="$1"
ZP="zoompan=z='1+0.0016*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=60:s=1080x1920:fps=30"
ov() { echo "-loop 1 -t $2 -i ov/$1.png"; }
ffmpeg -y -v error -stats \
 -ss 0 -t 14 -i "$V" \
 -loop 1 -t 2 -i src/photo1.jpg -loop 1 -t 2 -i src/photo2.jpg -loop 1 -t 2 -i src/photo3.jpg -loop 1 -t 2 -i src/photo4.jpg \
 -loop 1 -t 3.5 -i src/endbg.jpg \
 $(ov t1 3.5) $(ov t2 4) $(ov t3 3.5) $(ov t4 3) $(ov p1 2) $(ov p2 2) $(ov p3 2) $(ov p4 2) $(ov bar 22) $(ov end 3.5) \
 -i salut_music.mp3 \
 -filter_complex "
 [0:v]fps=30,scale=1080:1920,setsar=1,eq=saturation=1.2:contrast=1.05,format=yuv420p[v0];
 [1:v]scale=2160:3840,$ZP,trim=duration=2,format=yuv420p[v1];
 [2:v]scale=2160:3840,$ZP,trim=duration=2,format=yuv420p[v2];
 [3:v]scale=2160:3840,$ZP,trim=duration=2,format=yuv420p[v3];
 [4:v]scale=2160:3840,$ZP,trim=duration=2,format=yuv420p[v4];
 [5:v]fps=30,format=yuv420p,trim=duration=3.5[v5];
 [v0][v1][v2][v3][v4][v5]concat=n=6:v=1:a=0,settb=1/30[base];
 [6:v]fade=in:st=0:d=0.3:alpha=1,fade=out:st=3.2:d=0.3:alpha=1,setpts=PTS-STARTPTS+0/TB[o1];
 [7:v]fade=in:st=0:d=0.3:alpha=1,fade=out:st=3.7:d=0.3:alpha=1,setpts=PTS-STARTPTS+3.5/TB[o2];
 [8:v]fade=in:st=0:d=0.3:alpha=1,fade=out:st=3.2:d=0.3:alpha=1,setpts=PTS-STARTPTS+7.5/TB[o3];
 [9:v]fade=in:st=0:d=0.3:alpha=1,fade=out:st=2.7:d=0.3:alpha=1,setpts=PTS-STARTPTS+11/TB[o4];
 [10:v]fade=in:st=0:d=0.3:alpha=1,fade=out:st=1.7:d=0.3:alpha=1,setpts=PTS-STARTPTS+14/TB[o5];
 [11:v]fade=in:st=0:d=0.3:alpha=1,fade=out:st=1.7:d=0.3:alpha=1,setpts=PTS-STARTPTS+16/TB[o6];
 [12:v]fade=in:st=0:d=0.3:alpha=1,fade=out:st=1.7:d=0.3:alpha=1,setpts=PTS-STARTPTS+18/TB[o7];
 [13:v]fade=in:st=0:d=0.3:alpha=1,fade=out:st=1.7:d=0.3:alpha=1,setpts=PTS-STARTPTS+20/TB[o8];
 [14:v]fade=in:st=0:d=0.4:alpha=1,fade=out:st=21.6:d=0.4:alpha=1,setpts=PTS-STARTPTS[ob];
 [15:v]fade=in:st=0:d=0.5:alpha=1,setpts=PTS-STARTPTS+22/TB[oe];
 [base][o1]overlay=eof_action=pass[a1];[a1][o2]overlay=eof_action=pass[a2];[a2][o3]overlay=eof_action=pass[a3];
 [a3][o4]overlay=eof_action=pass[a4];[a4][o5]overlay=eof_action=pass[a5];[a5][o6]overlay=eof_action=pass[a6];
 [a6][o7]overlay=eof_action=pass[a7];[a7][o8]overlay=eof_action=pass[a8];[a8][ob]overlay=eof_action=pass[a9];
 [a9][oe]overlay=eof_action=pass,format=yuv420p[out]" \
 -map "[out]" -map 16:a -c:v libx264 -preset medium -crf 21 -profile:v high -pix_fmt yuv420p \
 -c:a aac -b:a 128k -t 25.5 -movflags +faststart salut_aktau_reklama.mp4
