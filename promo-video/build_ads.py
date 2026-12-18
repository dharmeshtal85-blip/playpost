#!/usr/bin/env python3
import os, math, subprocess, wave, struct
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W,H=1080,1920
NAVY=(7,11,20); NAVY2=(13,22,40); LIME=(163,230,53); WHITE=(255,255,255); MUTED=(180,195,215); ORANGE=(255,140,40)
BASE=os.path.expanduser('~/workspace/playpost-site')
OUT=os.path.join(BASE,'promo-video'); TMP='/tmp/ads'; os.makedirs(TMP,exist_ok=True)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(s,b=True): return ImageFont.truetype(FB if b else FR,s)

def bg(top=NAVY,bottom=NAVY2):
    im=Image.new('RGB',(W,H))
    d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(top[i]+(bottom[i]-top[i])*t) for i in range(3)))
    # glow dots
    rng=np.random.default_rng(7)
    for _ in range(60):
        x,y=rng.integers(0,W),rng.integers(0,H); r=rng.integers(2,6)
        d.ellipse([x-r,y-r,x+r,y+r],fill=(40,70,50))
    return im

def wrap(d,text,f,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines

def center_text(im,text,y,size,color=WHITE,maxw=960,spacing=1.12):
    d=ImageDraw.Draw(im); f=font(size)
    lines=[]
    for part in text.split('\n'): lines+=wrap(d,part,f,maxw)
    lh=int(size*spacing)
    for i,l in enumerate(lines):
        w=d.textlength(l,font=f)
        d.text(((W-w)/2,y+i*lh),l,font=f,fill=color)
    return y+len(lines)*lh

def pill(im,text,y,fill=LIME,color=(10,20,5),size=44):
    d=ImageDraw.Draw(im); f=font(size); w=d.textlength(text,font=f)
    x=(W-w)/2; pad=36
    d.rounded_rectangle([x-pad,y,x+w+pad,y+size+34],radius=50,fill=fill)
    d.text((x,y+14),text,font=f,fill=color)
    return y+size+34

def thumb(slug):
    return Image.open(os.path.join(BASE,'assets/thumbs',slug+'.webp')).convert('RGB')

def paste_round(im,img,x,y,w,h,r=28):
    img=img.resize((w,h),Image.LANCZOS)
    mask=Image.new('L',(w,h),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,w,h],radius=r,fill=255)
    im.paste(img,(x,y),mask)

def grid(im,slugs,y,cols=3,tw=300,gap=24):
    rows=math.ceil(len(slugs)/cols); th=int(tw*0.625)
    totalw=cols*tw+(cols-1)*gap; x0=(W-totalw)//2
    for i,s in enumerate(slugs):
        x=x0+(i%cols)*(tw+gap); yy=y+(i//cols)*(th+gap)
        paste_round(im,thumb(s),x,yy,tw,th)
    return y+rows*th+(rows-1)*gap

def logo_img(w=880):
    im=Image.open(os.path.join(BASE,'assets/playpost-daily-logo.png')).convert('RGB')
    return im.resize((w,int(w*im.height/im.width)),Image.LANCZOS)

def emblem(w=420):
    im=Image.open(os.path.join(BASE,'assets/logo-emblem.webp')).convert('RGB')
    return im.resize((w,w),Image.LANCZOS)

def endcard(url='dharmeshtal85-blip.github.io/playpost',cta='PLAY FREE'):
    im=bg(); lg=logo_img(900); im.paste(lg,((W-900)//2,420))
    y=center_text(im,cta,1150,110,LIME)
    y=center_text(im,'No sign-up. Just play.',y+30,54,MUTED)
    pill(im,url,y+70,size=40)
    return im

ALL=['wordle','connections','globle','krillion','framed','queens','milepost','worldle','strands','pokedoku','travle','bandle']
WORD=['wordle','connections','strands','spelling-bee','letter-boxed','the-mini','crossclimb','semantle','contexto','squardle','octordle','waffle']

def scenes_ad2():
    s=[]
    im=bg((26,18,38),(10,8,20))
    og=Image.open(os.path.expanduser('~/workspace/milepost-site/og-image.png')).convert('RGB')
    paste_round(im,og,60,300,960,504,36)
    center_text(im,'THE DAILY\nROAD TRIP GAME',900,96,WHITE)
    pill(im,'MILEPOST',1250,size=52)
    s.append(im)
    im=bg((26,18,38),(10,8,20))
    center_text(im,'Name a\npizza topping…',360,104,WHITE)
    y=grid(im,['milepost','krillion','boreen'],820,cols=3)
    center_text(im,'Everyone says pepperoni.',y+70,56,MUTED)
    s.append(im)
    im=bg((26,18,38),(10,8,20))
    center_text(im,'Rarer answer?',330,100,WHITE)
    center_text(im,'FURTHER\nYOU DRIVE',520,128,LIME)
    # tier bars
    d=ImageDraw.Draw(im); tiers=[('Everyone Said It',10,(150,160,175)),('Common',30,(96,165,250)),('Uncommon',60,(52,211,153)),('Sleeper',85,(251,191,36)),('Golden Milepost',100,ORANGE)]
    y=950
    for name,pts,col in tiers:
        d.rounded_rectangle([110,y,110+pts*8.4,y+64],radius=18,fill=col)
        d.text((140,y+12),f'{name}  {pts}',font=font(38),fill=(15,15,20) if pts>=30 else WHITE); y+=92
    s.append(im)
    im=bg((26,18,38),(10,8,20))
    center_text(im,'7 PROMPTS',420,130,LIME)
    center_text(im,'25 seconds each',620,72,WHITE)
    center_text(im,'One drive a day.\nHow far can you get?',860,60,MUTED)
    pill(im,'800 MILES = PERFECT DAY',1180,size=46)
    s.append(im)
    im=bg((26,18,38),(10,8,20))
    paste_round(im,thumb('milepost'),90,380,900,562,36)
    center_text(im,'Collect postcards.\nBeat your friends.',1080,72,WHITE)
    s.append(im)
    s.append(endcard('dharmeshtal85-blip.github.io/milepost-game','PLAY MILEPOST FREE'))
    return s

def scenes_ad3():
    s=[]
    im=bg(); center_text(im,'LOVE\nWORDLE?',380,140,WHITE); center_text(im,'Then you need this.',760,60,LIME)
    grid(im,WORD[:6],920); s.append(im)
    im=bg(); center_text(im,'14 WORD\nGAMES',340,110,LIME); center_text(im,'Fresh every single day',620,58,WHITE)
    grid(im,WORD[6:12],780); s.append(im)
    im=bg(); center_text(im,'Connections.\nStrands.\nSpelling Bee.',340,96,WHITE)
    grid(im,['connections','strands','spelling-bee'],900); center_text(im,'And 11 more.',1250,56,MUTED); s.append(im)
    im=bg(); center_text(im,'WORD • LOGIC\nGEOGRAPHY • TRIVIA',420,84,WHITE)
    center_text(im,'61 daily games in total',760,64,LIME); grid(im,ALL[:6],940); s.append(im)
    im=bg(); em=emblem(400); im.paste(em,((W-400)//2,360))
    center_text(im,'Every daily game.\nOne stop.',880,84,WHITE); pill(im,'PLAYPOST DAILY',1160,size=52); s.append(im)
    s.append(endcard()); return s

def scenes_ad4():
    s=[]
    im=bg((40,22,30),(12,10,24))
    d=ImageDraw.Draw(im); d.ellipse([290,300,790,800],fill=(255,170,60)); d.ellipse([350,360,730,740],fill=(255,205,90))
    center_text(im,'YOUR 5-MINUTE\nMORNING RITUAL',900,92,WHITE); s.append(im)
    im=bg((40,22,30),(12,10,24)); center_text(im,'Coffee first.',380,110,WHITE)
    center_text(im,'+ today\'s daily games',580,64,LIME); grid(im,ALL[:6],800); s.append(im)
    im=bg(); center_text(im,'NEW GAMES\nDROP',360,104,LIME); center_text(im,'EVERY MORNING',620,96,WHITE)
    pill(im,'6 AM PACIFIC',820,size=56); center_text(im,'Same drop for everyone.\nEvery single day.',1010,58,MUTED); s.append(im)
    im=bg(); center_text(im,'KEEP THE\nSTREAK ALIVE',380,104,WHITE)
    center_text(im,'Wordle today.\nMilepost tomorrow.\nNever miss a day.',820,62,MUTED); s.append(im)
    im=bg(); grid(im,ALL[6:12],340); center_text(im,'61 games.\nOne morning stop.',900,88,WHITE); s.append(im)
    s.append(endcard()); return s

def scenes_ad5():
    s=[]
    im=bg(); center_text(im,"CAN'T DECIDE\nWHAT TO PLAY?",380,100,WHITE)
    pill(im,'? ? ?',820,size=90); s.append(im)
    im=bg(); center_text(im,'TAP',360,90,MUTED); center_text(im,'SURPRISE ME',500,124,LIME)
    center_text(im,'A random daily game,\ninstantly.',760,60,WHITE); grid(im,ALL[:3],980); s.append(im)
    im=bg(); center_text(im,'SEE WHAT\'S\nTRENDING',360,96,WHITE)
    d=ImageDraw.Draw(im); y=760
    for i,slug in enumerate(['wordle','milepost','connections','globle']):
        paste_round(im,thumb(slug),110,y,240,150,20)
        d.text((390,y+45),f'#{i+1}',font=font(64),fill=LIME); y+=185
    s.append(im)
    im=bg(); center_text(im,'SAVE YOUR\nFAVOURITES ♡',400,104,WHITE)
    center_text(im,'Jump back in,\nevery morning.',760,62,MUTED); grid(im,ALL[3:9],1020); s.append(im)
    im=bg(); center_text(im,'61 GAMES',420,140,LIME); center_text(im,'ONE TAP',620,140,WHITE)
    grid(im,ALL[9:12],920); s.append(im)
    s.append(endcard()); return s

def music(path,seconds=20,bpm=124,root=220.0,seed=1):
    sr=44100; t=np.arange(sr*seconds)/sr; sig=np.zeros_like(t)
    beat=60/bpm; rng=np.random.default_rng(seed)
    scale=[1,9/8,5/4,3/2,5/3,2,9/4,5/2]
    for i in range(int(seconds/beat)):
        st=int(i*beat*sr); dur=int(0.22*sr)
        env=np.exp(-np.arange(dur)/(0.06*sr))
        sig[st:st+dur]+=0.55*np.sin(2*np.pi*55*np.arange(dur)/sr)*env  # kick-ish
        if i%2==1:
            hd=int(0.05*sr); sig[st:st+hd]+=0.12*rng.standard_normal(hd)*np.exp(-np.arange(hd)/(0.015*sr))
        # arp 2 notes per beat
        for k in range(2):
            s2=st+int(k*beat/2*sr); d2=int(beat/2*sr)
            f=root*scale[(i*2+k*3)%len(scale)]
            sig[s2:s2+d2]+=0.16*np.sin(2*np.pi*f*np.arange(d2)/sr)*np.exp(-np.arange(d2)/(0.18*sr))
        # bass
        bd=int(beat*sr); bf=root/2*[1,1,4/3,3/2][(i//4)%4]
        sig[st:st+bd]+=0.22*np.sin(2*np.pi*bf*np.arange(bd)/sr)*np.exp(-np.arange(bd)/(0.3*sr))
    fade=int(0.8*sr); sig[-fade:]*=np.linspace(1,0,fade); sig[:int(0.05*sr)]*=np.linspace(0,1,int(0.05*sr))
    sig=np.clip(sig/np.max(np.abs(sig))*0.85,-1,1)
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(struct.pack('<%dh'%len(sig),*(sig*32767).astype(np.int16)))

def build(name,scenes,bpm,root,seed):
    d=os.path.join(TMP,name); os.makedirs(d,exist_ok=True)
    per=20/len(scenes)
    inputs=[]; filters=[]
    for i,im in enumerate(scenes):
        p=os.path.join(d,f's{i}.png'); im.save(p)
        inputs+=['-i',p]
        zoom='min(zoom+0.0012,1.10)' if i%2==0 else 'if(eq(on,1),1.10,max(zoom-0.0012,1.0))'
        filters.append(f"[{i}:v]scale=1188:2112,zoompan=z='{zoom}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(per*30)}:s=1080x1920:fps=30,setsar=1[v{i}]")
    fc=';'.join(filters)+';'+''.join(f'[v{i}]' for i in range(len(scenes)))+f'concat=n={len(scenes)}:v=1:a=0[v]'
    wav=os.path.join(d,'music.wav'); music(wav,20,bpm,root,seed)
    out=os.path.join(OUT,name+'.mp4')
    cmd=['ffmpeg','-y']+inputs+['-i',wav,'-filter_complex',fc,'-map','[v]','-map',f'{len(scenes)}:a','-c:v','libx264','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','128k','-shortest',out]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(name+' failed')
    scenes[0].save(os.path.join(OUT,name+'-cover.jpg'),quality=90)
    print(name,'ok',os.path.getsize(out))

build('ad2-milepost',scenes_ad2(),112,196.0,2)
build('ad3-word-games',scenes_ad3(),128,261.6,3)
build('ad4-morning',scenes_ad4(),104,220.0,4)
build('ad5-surprise',scenes_ad5(),132,246.9,5)
