#!/usr/bin/env python3
import os, math, subprocess, wave, struct, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W,H=1080,1920
NAVY=(7,11,20); NAVY2=(13,22,40); LIME=(163,230,53); WHITE=(255,255,255); MUTED=(180,195,215)
BASE=os.path.expanduser('~/workspace/playpost-site')
OUT=os.path.join(BASE,'promo-video'); TMP='/tmp/ad6'; os.makedirs(TMP,exist_ok=True)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(s,b=True): return ImageFont.truetype(FB if b else FR,s)

def bg(top=NAVY,bottom=NAVY2,seed=7):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(top[i]+(bottom[i]-top[i])*t) for i in range(3)))
    rng=np.random.default_rng(seed)
    for _ in range(60):
        x,y=rng.integers(0,W),rng.integers(0,H); r=rng.integers(2,6)
        d.ellipse([x-r,y-r,x+r,y+r],fill=(40,70,50))
    return im

def center_text(im,text,y,size,color=WHITE):
    d=ImageDraw.Draw(im); f=font(size); lh=int(size*1.12)
    for i,l in enumerate(text.split('\n')):
        w=d.textlength(l,font=f); d.text(((W-w)/2,y+i*lh),l,font=f,fill=color)
    return y+len(text.split('\n'))*lh

def pill(im,text,y,fill=LIME,color=(10,20,5),size=44):
    d=ImageDraw.Draw(im); f=font(size); w=d.textlength(text,font=f)
    x=(W-w)/2; pad=36
    d.rounded_rectangle([x-pad,y,x+w+pad,y+size+34],radius=50,fill=fill)
    d.text((x,y+14),text,font=f,fill=color)
    return y+size+34

def thumb_path(p): return Image.open(p).convert('RGB')

def paste_round(im,img,x,y,w,h,r=28):
    img=img.resize((w,h),Image.LANCZOS)
    mask=Image.new('L',(w,h),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,w,h],radius=r,fill=255)
    im.paste(img,(x,y),mask)

def logo_img(w=880):
    im=Image.open(os.path.join(BASE,'assets/playpost-daily-logo.png')).convert('RGB')
    return im.resize((w,int(w*im.height/im.width)),Image.LANCZOS)

thumbs=sorted(glob.glob(os.path.join(BASE,'assets/thumbs','*.webp')))
assert len(thumbs)==61, len(thumbs)
# shuffle deterministically, milepost last-ish
rng=np.random.default_rng(42); order=list(rng.permutation(len(thumbs)))
thumbs=[thumbs[i] for i in order]

scenes=[]  # (image, duration_seconds)
# Hook 0-2.4s
for txt,col,size in [('61 GAMES.',WHITE,150),('60 SECONDS.',LIME,132),('GO!',WHITE,230)]:
    im=bg(); center_text(im,txt,760,size,col)
    if txt=='GO!':
        d=ImageDraw.Draw(im); d.rounded_rectangle([340,1080,740,1100],radius=10,fill=LIME)
    scenes.append((im,0.8))
# Rapid fire: counter 10..61 (52 flashes), durations 0.38 -> 0.09
counts=list(range(10,62))
durs=np.linspace(0.38,0.09,len(counts))
for i,(c,dur) in enumerate(zip(counts,durs)):
    im=bg(seed=100+i)
    d=ImageDraw.Draw(im)
    center_text(im,str(c),210,300,LIME)
    center_text(im,'GAMES',560,64,MUTED)
    paste_round(im,thumb_path(thumbs[i % 61]),90,720,900,562,36)
    # progress bar
    frac=(c-9)/52
    d.rounded_rectangle([90,1420,990,1460],radius=20,fill=(35,48,70))
    d.rounded_rectangle([90,1420,90+int(900*frac),1460],radius=20,fill=LIME)
    center_text(im,'PLAYPOST DAILY',1560,72,WHITE)
    scenes.append((im,float(dur)))
rapid=sum(d for _,d in scenes)
# Grid freeze
im=bg(); center_text(im,'ALL IN\nONE PLACE',300,120,WHITE)
cols,tw,gap=3,300,24; th=int(tw*0.625); x0=(W-(cols*tw+(cols-1)*gap))//2
for i,p in enumerate(thumbs[:12]):
    paste_round(im,thumb_path(p),x0+(i%cols)*(tw+gap),760+(i//cols)*(th+gap),tw,th)
scenes.append((im,2.2))
# Endcard freeze on logo
im=bg(); lg=logo_img(900); im.paste(lg,((W-900)//2,400))
center_text(im,'Every daily game. One stop.',1020,62,WHITE)
y=center_text(im,'PLAY FREE',1160,110,LIME)
center_text(im,'No sign-up. Just play.',y+24,54,MUTED)
pill(im,'dharmeshtal85-blip.github.io/playpost',y+170,size=40)
total=sum(d for _,d in scenes)
scenes.append((im,max(2.6,20-total)))
total=sum(d for _,d in scenes)
print('scenes',len(scenes),'rapid_end',round(rapid,2),'total',round(total,2))

def music(path,seconds,bpm=142,root=293.7,seed=6):
    sr=44100; n=int(sr*seconds); t=np.arange(n)/sr; sig=np.zeros(n)
    beat=60/bpm; rng=np.random.default_rng(seed)
    scale=[1,9/8,5/4,3/2,5/3,2,9/4,5/2]
    for i in range(int(seconds/beat)):
        st=int(i*beat*sr); dur=int(0.22*sr)
        env=np.exp(-np.arange(dur)/(0.06*sr))
        sig[st:st+dur]+=0.55*np.sin(2*np.pi*55*np.arange(dur)/sr)*env
        if i%2==1:
            hd=int(0.05*sr); sig[st:st+hd]+=0.12*rng.standard_normal(hd)*np.exp(-np.arange(hd)/(0.015*sr))
        for k in range(2):
            s2=st+int(k*beat/2*sr); d2=int(beat/2*sr)
            f=root*scale[(i*2+k*3)%len(scale)]
            sig[s2:s2+d2]+=0.16*np.sin(2*np.pi*f*np.arange(d2)/sr)*np.exp(-np.arange(d2)/(0.18*sr))
        bd=int(beat*sr); bf=root/2*[1,1,4/3,3/2][(i//4)%4]
        sig[st:st+bd]+=0.22*np.sin(2*np.pi*bf*np.arange(bd)/sr)*np.exp(-np.arange(bd)/(0.3*sr))
    fade=int(0.8*sr); sig[-fade:]*=np.linspace(1,0,fade); sig[:int(0.05*sr)]*=np.linspace(0,1,int(0.05*sr))
    sig=np.clip(sig/np.max(np.abs(sig))*0.85,-1,1)
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(struct.pack('<%dh'%len(sig),*(sig*32767).astype(np.int16)))

inputs=[]; filters=[]
for i,(im,dur) in enumerate(scenes):
    p=os.path.join(TMP,f's{i}.png'); im.save(p); inputs+=['-i',p]
    frames=max(2,int(round(dur*30)))
    filters.append(f"[{i}:v]scale=1080:1920,zoompan=z='min(zoom+0.0015,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps=30,setsar=1[v{i}]")
fc=';'.join(filters)+';'+''.join(f'[v{i}]' for i in range(len(scenes)))+f'concat=n={len(scenes)}:v=1:a=0[v]'
wav=os.path.join(TMP,'music.wav'); music(wav,total)
out=os.path.join(OUT,'ad6-rapidfire.mp4')
cmd=['ffmpeg','-y']+inputs+['-i',wav,'-filter_complex',fc,'-map','[v]','-map',f'{len(scenes)}:a','-c:v','libx264','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','128k','-shortest',out]
r=subprocess.run(cmd,capture_output=True,text=True)
if r.returncode: print(r.stderr[-3000:]); raise SystemExit('failed')
scenes[-1][0].save(os.path.join(OUT,'ad6-rapidfire-cover.jpg'),quality=90)
print('ok',out,os.path.getsize(out))
