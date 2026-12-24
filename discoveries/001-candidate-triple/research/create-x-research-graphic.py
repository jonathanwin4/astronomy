from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

# Static research graphic, drawn from archived project search counts and held-out RMS values.
W,H=1800,1125
BG="#F6F3EA"; INK="#182B25"; MUTE="#53665C"; GREEN="#17694F"; CLAY="#B25840"; LINE="#C9CEC0"; PALE="#E6EBE1"
im=Image.new("RGB",(W,H),BG)
d=ImageDraw.Draw(im)
fonts=Path("C:/Windows/Fonts")
def f(size,face="regular"):
    files={"regular":"segoeui.ttf","bold":"segoeuib.ttf","semi":"seguisb.ttf","mono":"consola.ttf","serif":"georgia.ttf"}
    return ImageFont.truetype(str(fonts/files[face]),size)
def txt(x,y,s,size=30,face="regular",color=INK,anchor="la"):
    d.text((x,y),s,font=f(size,face),fill=color,anchor=anchor)
def rule(x1,y,x2): d.line((x1,y,x2,y),fill=LINE,width=2)
def label(x,y,s):txt(x,y,s,25,"mono",MUTE)
margin=84
label(margin,54,"JONATHAN WIN   /   GAIA DR4 RESEARCH")
txt(W-margin,54,"@jonathanwin_",26,"mono",MUTE,"ra")
rule(margin,101,W-margin)
txt(margin,136,"A known binary may be",73,"serif")
txt(margin,219,"a triple star system.",73,"serif",GREEN)
txt(margin,325,"Candidate co-moving third companion  ·  2MASS J08372671+0018119",30,"regular",MUTE)
rule(margin,384,W-margin)
# Search scale
x=margin; right=865
label(x,414,"01   SEARCH")
txt(x,454,"1,027,381",111,"bold",GREEN)
txt(x,580,"Gaia sources screened",38,"semi")
txt(x,634,"Across 24 sky fields",28,"regular",MUTE)
rule(x,696,815)
stages=[("6,794","Initial triple configurations"),("346","Isolated, quality-filtered candidates"),("6","Shortlisted leads")]
for i,(n,s) in enumerate(stages):
    yy=719+i*73
    txt(x,yy,n,49,"bold")
    txt(x+215,yy+12,s,28,"regular",MUTE)
# Evidence
d.line((right,414,right,947),fill=LINE,width=2)
cx=920
label(cx,414,"02   EVIDENCE")
txt(cx,460,"14×",100,"bold",GREEN)
txt(cx+232,481,"lower RMS",43,"semi")
txt(cx+232,536,"prediction error",34,"regular",MUTE)
txt(cx,603,"51 matched Gaia scans  ·  held-out model test",28,"regular",MUTE)
bar_x=cx
bar_w=700
maxv=40
for y,name,val,color in [(683,"Stationary background",37.95,CLAY),(800,"Shared motion",2.75,GREEN)]:
    txt(bar_x,y,name,30,"semi")
    txt(W-margin,y,f"{val:.2f} mas",30,"bold",color,"ra")
    d.rectangle((bar_x,y+48,bar_x+bar_w,y+77),fill=PALE)
    d.rectangle((bar_x,y+48,bar_x+bar_w*val/maxv,y+77),fill=color)
txt(cx,913,"Gravitational binding remains unconfirmed.",28,"regular",MUTE)
rule(margin,964,W-margin)
txt(margin,990,"A–B  0.784″",29,"bold")
txt(465,990,"AB–C projected  ~8,000 AU",29,"bold")
txt(946,990,"Distance  ~980 light-years",29,"bold")
txt(margin,1049,"Gaia DR4 · Subaru HSC-SSP · SkyDex PR #2669 · Open data and analysis",24,"mono",MUTE)
txt(W-margin,1049,"PUBLISHED 22 DEC 2026",24,"mono",MUTE,"ra")
out=Path("SkyDex-X-research-graphic.png")
im.save(out,optimize=True)
im.resize((1080,675),Image.Resampling.LANCZOS).save("cache/x-research-preview.png")
print(out.resolve(),out.stat().st_size)

