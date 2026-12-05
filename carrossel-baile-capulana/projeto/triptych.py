import sys,numpy as np
from PIL import Image, ImageFilter
from rembg import remove,new_session
exec(open('compose.py').read().split('sess=new_session')[0].split("W,H=1080,1350")[1].replace('SS=1.25','')) if False else None
M='/home/user/AMF/carrossel-baile-capulana/midia/slide-01/'
W,H=1080,1350; G=int(sys.argv[2]) if len(sys.argv)>2 else 8
PW=(W-2*G)//3
def grade(img):
    a=np.asarray(img).astype(np.float32)/255
    l=(0.3*a[...,0]+0.59*a[...,1]+0.11*a[...,2])[...,None]
    des=l+(a-l)*0.62
    lc=np.clip((l-0.04)/0.96,0,1)**1.12
    sh=np.array([0.10,0.06,0.035]); mid=np.array([0.55,0.36,0.22]); hi=np.array([1.0,0.90,0.76])
    gm=np.where(lc<0.5, sh+(mid-sh)*(lc/0.5), mid+(hi-mid)*((lc-0.5)/0.5))
    out=des*0.45+gm*0.55
    out=out*np.array([1.04,0.98,0.88])
    out=np.clip(out,0,1)**1.12*0.9
    return Image.fromarray((out.clip(0,1)*255).astype(np.uint8))
sess=new_session('u2net_human_seg')
canvas=Image.new('RGB',(W,H),(10,7,5)); maskc=Image.new('L',(W,H),0)
# (file, cx source, mode, cut)
panels=[('capa-foto-1-casal-tapete.jpg',570,'fill',True),('capa-foto-2-reis.jpg',640,'fill',True),('capa-foto-3-neon.jpg',705,'fitw',False)]
for k,(f,cx,mode,cut) in enumerate(panels):
    im=Image.open(M+f).convert('RGB'); x0=k*(PW+G)
    if mode=='fill':
        sw=int(im.height*PW/H); c=im.crop((cx-sw//2,0,cx+sw//2,im.height)).resize((PW,H),Image.LANCZOS); y=0
    else:
        sw=740; s=PW/sw; c=im.crop((cx-sw//2,0,cx+sw//2,im.height)); c=c.resize((PW,int(im.height*s)),Image.LANCZOS); y=150
    g=grade(c)
    if mode=='fitw':
        # soft fade top/bottom edges into dark
        fm=Image.new('L',g.size,255); fa=np.asarray(fm).astype(np.float32)
        hh=g.height; yy=np.arange(hh)[:,None]
        fa=fa*np.clip(yy/140,0,1)*np.clip((hh-yy)/140,0,1); fm=Image.fromarray(fa.astype(np.uint8))
        canvas.paste(g,(x0,y),fm)
    else: canvas.paste(g,(x0,y))
    if cut:
        m=remove(c,session=sess,only_mask=True).convert('L').filter(ImageFilter.GaussianBlur(1.0))
        maskc.paste(m,(x0,y))
# global darkening / vignette
a=np.asarray(canvas).astype(np.float32)/255
yy=np.linspace(0,1,H)[:,None]; xx=np.linspace(-1,1,W)[None,:]
topdark=np.clip(0.40+(yy/0.55)*0.60,0,1); vig=1-0.40*np.clip(((xx**2)*0.9+((yy-0.45)*1.6)**2)-0.25,0,1)
a=a*(topdark*vig)[...,None]
base=Image.fromarray((a.clip(0,1)*255).astype(np.uint8)).convert('RGBA')
big=Image.open('capa-big.png'); top=Image.open('capa-top.png')
out=Image.alpha_composite(base,big)
person=base.copy(); person.putalpha(maskc); out=Image.alpha_composite(out,person)
out=Image.alpha_composite(out,top).convert('RGB')
o=np.asarray(out).astype(np.int16)+np.random.default_rng(3).integers(-8,9,(H,W,1),dtype=np.int16)
Image.fromarray(o.clip(0,255).astype(np.uint8)).save(sys.argv[1])
