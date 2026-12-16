# -*- coding: utf-8 -*-
"""Mineral & Dispatch Theme - icon candidates. Code-drawn, transparent, flat."""
import io, math, os
from PIL import Image, ImageDraw, ImageFont

S=3; W=1024
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,"assets","logo-candidates")

INK=(16,20,24,255)
SLATE=(38,50,64,255)
MAUVE=(98,86,108,255)
SILVER=(208,208,208,255)
STEEL=(121,139,162,255)
COBALT=(57,82,121,255)
PAPER=(248,246,242,255)
BLUSH=(235,204,206,255)
LILAC=(162,134,163,255)
MIST=(204,211,218,255)
DEEP=(1,18,36,255)

LIGHT_BG=(211,215,220,255)
DARK_BG=(28,36,46,255)
LIGHT_INK=(38,50,64,255)
DARK_INK=(248,246,242,255)
FONT_DIR=r"C:\Windows\Fonts"
COLORS=[INK,MAUVE,SILVER,STEEL,COBALT]

def font(n,s):
    try: return ImageFont.truetype(os.path.join(FONT_DIR,n),s)
    except Exception: return ImageFont.load_default()
def scr(p): return (p[0]*S,p[1]*S)
def wd(v): return max(1,int(round(v*S)))
def canvas(): return Image.new("RGBA",(W*S,W*S),(0,0,0,0))
def finish(i): return i.resize((W,W),Image.LANCZOS)
def poly(d,pts,c): d.polygon([scr(p) for p in pts],fill=c)
def disc(d,ctr,r,c): d.ellipse([ctr[0]*S-r*S,ctr[1]*S-r*S,ctr[0]*S+r*S,ctr[1]*S+r*S],fill=c)
def rrect(d,b,r,c): d.rounded_rectangle([b[0]*S,b[1]*S,b[2]*S,b[3]*S],radius=r*S,fill=c)
def line(d,pts,c,w): d.line([scr(p) for p in pts],fill=c,width=wd(w),joint="curve")

def cand_envelope():
    img=canvas(); d=ImageDraw.Draw(img)
    for i,c in enumerate(COLORS):
        x=260+i*112
        rrect(d,(x,230,x+96,520),14,c)
    poly(d,[(210,470),(512,800),(814,470),(814,800),(210,800)],INK)
    poly(d,[(210,470),(512,690),(814,470),(512,300)],SLATE)
    return finish(img)

def cand_stack():
    img=canvas(); d=ImageDraw.Draw(img)
    for i,c in enumerate(COLORS):
        y=790-i*120
        rrect(d,(250,y-70,774,y+54),20,c)
        rrect(d,(292,y-92,732,y-56),12,PAPER)
    return finish(img)

def cand_crystals():
    img=canvas(); d=ImageDraw.Draw(img)
    for i,c in enumerate(COLORS):
        cx=250+i*132
        poly(d,[(cx,420),(cx+72,300),(cx+124,480),(cx+64,820),(cx-16,480)],c)
        poly(d,[(cx,420),(cx+72,300),(cx+124,480),(cx+64,480)],PAPER)
    return finish(img)

def cand_file():
    img=canvas(); d=ImageDraw.Draw(img)
    rrect(d,(270,170,754,854),30,PAPER)
    rrect(d,(320,220,704,320),18,INK)
    for i,c in enumerate(COLORS):
        y=380+i*92
        rrect(d,(320,y,704,y+66),16,c)
    line(d,[(320,860),(704,860)],INK,12)
    return finish(img)

def cand_compass():
    img=canvas(); d=ImageDraw.Draw(img)
    disc(d,(512,512),300,INK)
    for i,c in enumerate(COLORS):
        a=-math.pi/2+i*2*math.pi/5
        b=a+2*math.pi/5
        poly(d,[(512,512),
                (512+250*math.cos(a),512+250*math.sin(a)),
                (512+250*math.cos((a+b)/2),512+250*math.sin((a+b)/2))],c)
    disc(d,(512,512),74,PAPER)
    disc(d,(512,512),30,COBALT)
    return finish(img)

def cand_postmark():
    img=canvas(); d=ImageDraw.Draw(img)
    disc(d,(512,512),300,PAPER)
    for i,c in enumerate(COLORS):
        a=-math.pi/2+i*2*math.pi/5
        x=512+190*math.cos(a); y=512+190*math.sin(a)
        disc(d,(x,y),70,c)
    disc(d,(512,512),70,INK)
    disc(d,(512,512),28,SILVER)
    return finish(img)

CANDIDATES=[
 ("01","dispatch-envelope",cand_envelope),
 ("02","card-stack",cand_stack),
 ("03","mineral-crystals",cand_crystals),
 ("04","swatch-file",cand_file),
 ("05","compass",cand_compass),
 ("06","postmark",cand_postmark),
]

def centered(d,ctr,text,f,col):
    b=d.textbbox((0,0),text,font=f)
    d.text((ctr[0]-(b[2]-b[0])/2-b[0],ctr[1]-(b[3]-b[1])/2-b[1]),text,font=f,fill=col)

def sheet(icons,bg,ink,path):
    cw,ch=420,540;m,g,h=40,26,118
    sw=m*2+cw*3+g*2;sh=m+h+ch*2+g+m
    im=Image.new("RGBA",(sw,sh),bg);d=ImageDraw.Draw(im)
    ft=font("segoeuib.ttf",40);fn=font("segoeuib.ttf",30)
    fna=font("segoeui.ttf",26);fs=font("segoeui.ttf",20)
    centered(d,(sw/2,m+34),"MINERAL & DISPATCH THEME",ft,ink)
    centered(d,(sw/2,m+82),"icon candidates",fs,ink)
    for i,(num,name,icon) in enumerate(icons):
        r,c=divmod(i,3);gx=m+c*(cw+g);gy=m+h+r*(ch+g)
        im.alpha_composite(icon.resize((260,260),Image.LANCZOS),(gx+(cw-260)//2,gy+30))
        centered(d,(gx+cw/2,gy+330),num,fn,ink)
        centered(d,(gx+cw/2,gy+372),name,fna,ink)
        centered(d,(gx+cw/2,gy+404),"1024 x 1024  PNG",fs,ink)
    save(im.convert("RGB"),path)

def strip(icons,path):
    sz,g,m=150,18,30
    sw=m*2+sz*len(icons)+g*(len(icons)-1);sh=m*2+sz+34
    im=Image.new("RGBA",(sw,sh),LIGHT_BG);d=ImageDraw.Draw(im)
    f=font("segoeuib.ttf",20)
    for i,(num,_n,icon) in enumerate(icons):
        x=m+i*(sz+g)
        im.alpha_composite(icon.resize((sz,sz),Image.LANCZOS),(x,m))
        centered(d,(x+sz/2,m+sz+16),num,f,LIGHT_INK)
    save(im.convert("RGB"),path)

def save(img,path):
    buf=io.BytesIO();img.save(buf,format="PNG")
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,"wb") as fh: fh.write(buf.getvalue())

def main():
    os.makedirs(OUT,exist_ok=True)
    icons=[]
    for num,name,fn in CANDIDATES:
        icon=fn();box=icon.getbbox()
        if box is None: raise AssertionError(name+" empty")
        if box[0]<70 or box[1]<70 or box[2]>954 or box[3]>954:
            raise AssertionError(name+" out of safe area: "+str(box))
        save(icon,os.path.join(OUT,"%s-%s.png"%(num,name)))
        print("wrote",num,name,box)
        icons.append((num,name,icon))
    sheet(icons,LIGHT_BG,LIGHT_INK,os.path.join(OUT,"contact-light.png"))
    sheet(icons,DARK_BG,DARK_INK,os.path.join(OUT,"contact-dark.png"))
    strip(icons,os.path.join(OUT,"inline-strip.png"))
    print("wrote contact sheets")

if __name__=="__main__": main()
