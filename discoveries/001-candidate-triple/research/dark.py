from pathlib import Path
import yaml, imageio_ffmpeg as ff
from functools import lru_cache
exec(Path('pd4plate.py').read_text(encoding='utf8').split('im=panel')[0])
data=yaml.safe_load(next(Path('PD004-SkyDex/findings').glob('gaia-083726*.md')).read_text(encoding='utf8').split('---')[1])
v=np.array([s['points'] for s in data['viewer_data']['plot']['series']])[:,:,1]
print(v.shape,v.max(),np.mean(v**2,axis=1)**.5,flush=True)
W,H=1600,1160
bg='#050507';ink='#faf8f6';dim='#b9b9c6';jade='#bfb0ff';peach='#ffac86';line='#454450'
@lru_cache(None)
def font(sz,f):return ImageFont.truetype('C:/Windows/Fonts/'+['segoeui','georgia','consola','seguisb'][f]+'.ttf',sz)
def tx(x,y,s,sz=26,f=0,c=ink,a='lm'):
 d.text((x,y),s,font=font(sz,f),fill=c,anchor=a,stroke_width=2 if 230<y<945 else 0,stroke_fill='#050507')
def ln(x,y,X,Y,c=line,w=2):d.line((x,y,X,Y),fill=c,width=w)
def smooth(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
N=720;Y=224;h=720
def tiles(cx,cy,width):
 yy,xx=np.indices((h,N));coord=[cy-(yy-359.5)*width/N,cx+(xx-359.5)*width/N]
 def sample(a):return np.maximum(0,map_coordinates(np.nan_to_num(a),coord,order=3))
 b=sample(g);a=sample(r)*.78
 def out(x):
  z=(x/18)**1.22 if width<30 else np.arcsinh(x/.17)/5.6
  return Image.fromarray(np.clip(z*247+[2,2,5],0,255).astype('uint8'))
 return [out(np.stack([a,(a+b)*.48,b],axis=-1)),out(b[:,:,None]*[.67,.76,1]),out(a[:,:,None]*[1,.72,.49])]
L=[Image.open("../media/skydex-dr10.jpg").resize((720,720),Image.Resampling.LANCZOS)]*3;R=tiles(640.25,637.25,19)
def frame(t):
 global d
 im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
 chart=t>=6.6
 tx(64,53,'SKYDEX    /    GAIA DR4',26,2,jade)
 tx(1536,53,'@jonathanwin_',27,2,dim,'rm')
 ln(64,95,1536,95)
 tx(64,155,'A third star in a known binary?',59,1)
 tx(1536,158,'2MASS J08372671+0018119',28,2,dim,'rm')
 k=1 if 2.1<=t<3.5 else 2 if 3.5<=t<4.9 else 0
 for i,(x,T) in enumerate([(64,L),(816,R)]):
  tile=T[k].copy()
  for start,j in [(2.1,0),(3.5,1),(4.9,2)]:
   if i and start<=t<start+.48:
    p=int(N*smooth((t-start)/.48));tile.paste(T[j].crop((p,0,N,h)),(p,0))
    ImageDraw.Draw(tile).line((p,0,p,h),fill=ink,width=2)
  im.paste(tile,(x,Y))
  d.rectangle((x,Y,x+N,Y+h),outline=line,width=2)
  tx(x+28,266,['Legacy Survey DR10','Subaru HSC'][i],30,3)
  if i:tx(x+690,266,['g + r','g band','r band'][k],26,2,[ink,jade,peach][k],'rm')
  scale=[103,226][i];ln(x+32,901,x+32+scale,901,ink,4);tx(x+48+scale,900,['10″','1″'][i],26,2)
 ax,ay=424,584
 d.rectangle((ax-34,ay-34,ax+34,ay+34),outline=jade,width=2)
 tx(ax,ay-72,'A + B',32,3,jade,'mm');tx(693,567,'C',32,3,ink,'mm')
 tx(1036,499,'A',40,3,peach,'rm');ln(1052,499,1098,499,peach)
 tx(1316,667,'B',40,3,jade);ln(1256,667,1302,667,jade)
 tx(64,992,'A and C are the known pair.',36,1)
 tx(64,1045,'26.925″ apart on the sky',27,0,dim)
 tx(816,992,'B lies just 0.784″ from A.',36,1)
 tx(816,1045,'Subaru reveals two sources in the central glow.',27,0,dim)
 if chart:
  base=im.copy()
  d.rectangle((816,Y,1536,1073),fill=bg)
  d.rectangle((816,Y,1536,944),outline=line,width=2)
  tx(849,292,'Which model predicts B’s position?',34,3)
  tx(849,363,'Prediction error per scan (mas)',26,0,dim)
  for j in [0,30,60,90]:
   y=775-j*3.8;ln(910,y,1495,y,line,1);tx(890,y,str(j),24,2,dim,'rm')
  for j,c in enumerate([peach,jade]):
   for i,z in enumerate(v[j]):
    x=918+i*11.34;y=775-z*3.8
    if i<=50*smooth((t-6.9)/2.7):
     d.ellipse((x-5,y-5,x+5,y+5),fill=c)
  for i in [1,10,20,30,40,51]:tx(918+(i-1)*11.34,814,str(i),23,2,dim,'mm')
  tx(1176,889,'51 Gaia scans in time order',26,0,ink,'mm')
  tx(816,990,'Stationary background',28,3,peach);tx(1536,990,'37.95 mas RMS',28,2,peach,'rm')
  tx(816,1044,'Shared motion',28,3,jade);tx(1536,1044,'2.75 mas RMS',28,2,jade,'rm')
  d.rectangle((60,959,790,1071),fill=bg)
  tx(64,992,'B appears to move with A.',36,1)
  tx(64,1044,'Shared motion alone cannot prove binding.',26,0,dim)
  im=Image.blend(base,im,smooth((t-6.6)/.42));d=ImageDraw.Draw(im)
 ln(64,1088,1536,1088);ln(64,1088,64+1472*t/13,1088,jade,3)
 tx(64,1123,'LEGACY SURVEY DR10   /   SUBARU HSC-SSP PDR3   /   ESA GAIA DR4',22,2,dim)
 tx(1536,1123,['01   THE FIELD','02   FILTER SWEEP','03   MOTION TEST'][2 if chart else int(t>=2.1)],23,2,jade,'rm')
 return im
for t in [0,3,4,11]:
 im=frame(t);im.resize((800,580)).save('cache/darklook%d.png'%t)
 if not t:im.save('SkyDex-dark-field.png')
 if t==11:im.save('SkyDex-dark-motion.png')
if __name__=='__main__':
 writer=ff.write_frames('SkyDex-dark-reveal.mp4',(W,H),fps=30,codec='libx264',macro_block_size=1,output_params=['-crf','16','-movflags','+faststart','-threads','4'])
 writer.send(None)
 for i in range(390):writer.send(frame(i/30).tobytes())
 writer.close()


