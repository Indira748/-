# Сторис постері: src/frame.png + ov/bar.png → salut_aktau_poster.jpg
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; B='/usr/share/fonts/opentype/inter/Inter-Black.otf'; BD='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
GOLD=(255,200,40); WH=(255,255,255)
im=Image.open('src/frame.png').convert('RGBA')
g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g)
for y in range(900): d.line([(0,y),(W,y)],fill=(10,8,30,int(215*(1-y/900)**0.8)))
im=Image.alpha_composite(im,g); d=ImageDraw.Draw(im)
def c(t,p,s,y,col,sw=5):
    f=ImageFont.truetype(p,s)
    while f.getlength(t)>W-120: s-=2; f=ImageFont.truetype(p,s)
    d.text(((W-f.getlength(t))/2,y),t,font=f,fill=col,stroke_width=sw,stroke_fill=(0,0,0))
c('ЖАҢА ЖЫЛҒА',B,110,110,GOLD); c('САЛЮТТАР',B,140,240,WH)
c('Ақтауда салюттің түр-түрі бар!',BD,60,420,WH,4)
c('Жаңа жыл · Той · Туған күн',BD,56,510,GOLD,3)
d.rounded_rectangle([110,620,W-110,770],radius=30,fill=(220,30,60))
t='400 – 18 000 теңге'; s=84
f=ImageFont.truetype(B,s)
while f.getlength(t)>W-300: s-=2; f=ImageFont.truetype(B,s)
d.text(((W-f.getlength(t))/2,695-(f.getbbox(t)[1]+f.getbbox(t)[3])/2),t,font=f,fill=WH)
im=Image.alpha_composite(im,Image.open('ov/bar.png'))
im.convert('RGB').save('salut_aktau_poster.jpg',quality=92)
