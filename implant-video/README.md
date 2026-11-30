# Тіс импланты қалай салынады — қазақша видео

`implant_video_kk.mp4` — 1920×1080, 30 fps, 2:42, қазақша дауыс + субтитр + фондық музыка.

Қайта жинау:
1. `python3 make_audio.py <kk_KZ-issai-high.onnx> <audio_dir>` — Piper (ISSAI) қазақ дауысымен `script.json` мәтінін оқиды, `timeline.json` жасайды
2. `python3 make_music.py <audio_dir>/music.wav 162.5` — фондық музыка (синтезделген)
3. `timeline.json` → `timeline.js`, содан кейін `node render.js <out> <worker> 4` — `scene.html` анимациясын кадрлап рендерлейді
4. ffmpeg арқылы бейне + дауыс + музыка біріктіріледі
