# Retention Message 16:9 — bản đúng bộ nhận diện Artasy (màu Figma, Petrona, icon store)
import numpy as np, colorsys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os
HERE=os.path.dirname(os.path.abspath(__file__))
ART=os.path.join(HERE,'..','retention_16x9_3840x2160.png')
ICON=os.path.join(HERE,'icon_1024.png')
FONT=os.path.join(HERE,'..','..','..','..','product-info','brand-assets','fonts','petrona','Petrona[wght].ttf')
PRIMARY=(0xAE,0x61,0xE5); PAPER=(0xF2,0xEF,0xF3); DOT=(0xE3,0xDF,0xE6); INK=(0x3E,0x3B,0x47)
WHEEL=['#F084A4','#F59F84','#9EC582','#C0B2E3','#AE61E5']
def hexrgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def build(W):
    k=W/3840; H=round(2160*k); S=lambda v:round(v*k)
    art=Image.open(ART).convert('RGB').resize((W,H),Image.LANCZOS)
    # dịch tông tím của tranh về hue của Color/Primary (~277°) — chỉ vùng tím, giữ nguyên sáng/bão hoà
    a=np.asarray(art).astype(float)/255
    mx,mn=a.max(2),a.min(2); d=mx-mn+1e-9
    r,g,b=a[...,0],a[...,1],a[...,2]
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    s=d/(mx+1e-9)
    m=((h>250)&(h<290)&(s>.15))
    h2=np.where(m,np.clip(h+11,0,360),h)
    # hsv→rgb
    s=np.where(m,np.minimum(s*1.35,1),s); c=mx*s; hp=h2/60; x=c*(1-np.abs(hp%2-1)); z=np.zeros_like(c)
    idx=np.floor(hp).astype(int)%6
    lut=[(c,x,z),(x,c,z),(z,c,x),(z,x,c),(x,z,c),(c,z,x)]
    out=np.zeros_like(a)
    for i,(R,G,B) in enumerate(lut):
        sel=idx==i; out[...,0][sel]=R[sel];out[...,1][sel]=G[sel];out[...,2][sel]=B[sel]
    out+= (mx-c)[...,None]
    art=Image.fromarray((np.clip(out,0,1)*255).astype('uint8'))
    # nền giấy + lưới chấm (Background/Coloring Free Mode)
    bg=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(bg)
    step=S(56); r_=S(3.2)
    for y in range(step//2,H,step):
        for x in range(step//2,W,step): d.ellipse([x-r_,y-r_,x+r_,y+r_],fill=DOT)
    # thẻ tranh
    cw,ch=S(2050),S(1800); cx,cy=S(1650),(H-ch)//2
    crop=art.crop((S(955),S(360),S(955)+cw,S(360)+ch))
    mask=Image.new('L',(cw,ch),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,cw-1,ch-1],radius=S(96),fill=255)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([cx,cy+S(20),cx+cw,cy+ch+S(20)],radius=S(96),fill=(62,59,71,70))
    bg=Image.alpha_composite(bg.convert('RGBA'),sh.filter(ImageFilter.GaussianBlur(S(40)))).convert('RGB')
    bg.paste(crop,(cx,cy),mask)
    d=ImageDraw.Draw(bg)
    # icon = logo Artasy
    ic=Image.open(ICON).convert('RGB').resize((S(460),S(460)),Image.LANCZOS)
    im_=Image.new('L',ic.size,0); ImageDraw.Draw(im_).rounded_rectangle([0,0,ic.size[0]-1,ic.size[1]-1],radius=S(103),fill=255)
    pcx=cx//2+S(20); ix=pcx-S(230); iy=S(560)
    sh2=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh2).rounded_rectangle([ix,iy+S(16),ix+S(460),iy+S(476)],radius=S(103),fill=(174,97,229,90))
    bg=Image.alpha_composite(bg.convert('RGBA'),sh2.filter(ImageFilter.GaussianBlur(S(36)))).convert('RGB')
    bg.paste(ic,(ix,iy),im_); d=ImageDraw.Draw(bg)
    # wordmark Petrona Bold
    f=ImageFont.truetype(FONT,S(168)); f.set_variation_by_axes([700])
    tw=d.textlength('Artasy',font=f); d.text((pcx-tw/2,iy+S(540)),'Artasy',font=f,fill=INK)
    # hàng chấm màu bánh xe màu
    n=len(WHEEL); gap=S(64); rr=S(15); x0=pcx-((n-1)*gap)//2; yy=iy+S(540)+S(260)
    for i,hx in enumerate(WHEEL): d.ellipse([x0+i*gap-rr,yy-rr,x0+i*gap+rr,yy+rr],fill=hexrgb(hx))
    return bg
build(3840).save(os.path.join(HERE,'..','retention_brand_16x9_3840x2160.png'))
build(5244).save(os.path.join(HERE,'..','retention_brand_16x9_5244x2950.png'))
build(1600).save(os.path.join(HERE,'prev.png'))
