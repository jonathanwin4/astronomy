from PIL import Image,ImageDraw,ImageFont,ImageChops
import numpy as np,math,sys,functools
from astropy.io import fits
import imageio_ffmpeg as ff
from math import sin,cos,pi
N=916;H=868
@functools.lru_cache(None)
def font(n,k):return ImageFont.truetype('C:/Windows/Fonts/'+['seguisb','segoeuib','consola'][k]+'.ttf',n)
def text(im,x,y,s,n=30,c='white',k=0,anc='lm',shade=True):
 d=ImageDraw.Draw(im)
 if shade:d.text((x+1,y+2),s,font=font(n,k),anchor=anc,fill='#080e1b',stroke_width=2)
 d.text((x,y),s,font=font(n,k),anchor=anc,fill=c)
def array(a):return Image.fromarray(np.clip(a,0,255).astype('uint8'))
Y,X=np.mgrid[:1080,:1920]
base=array(np.array([228,237,254])+X[:,:,None]/1920*[15,-8,-14]+Y[:,:,None]/1080*[4,2,-4])
ink='#141f35'
text(base,40,54,'PD-004',50,ink,1,shade=False)
text(base,244,56,'Candidate triple star system',41,ink,0,shade=False)
text(base,1877,56,'Jonathan Win   /   2026',31,ink,0,'rm',False)
text(base,42,1025,'Gaia DR4 3078230858072354432',31,ink,0,shade=False)
text(base,1877,1025,'Illustrative orbits and sizes  •  Binding unconfirmed',29,ink,0,'rm',False)
mask=Image.new('L',(N,H));ImageDraw.Draw(mask).rounded_rectangle((0,0,N-1,H-1),17,fill=255)
g,r,z=fits.getdata('cache/nov-pd4hscwide')[:,::-1,:]
wide=array([5,7,14]+np.arcsinh(np.maximum(np.stack([z*.32+r*.37,r*.72+g*.25,g*1.25],2),0)*1.35)*43)
close=array([6,10,20]+np.maximum(np.stack([r/20,(g/17+r/20)*.5,g/17],2),0)**.87*[245,215,238])
left=wide.resize((N,H),Image.Resampling.BICUBIC,box=(510,490,910,490+H*400/N))
d=ImageDraw.Draw(left)
def ring(d,x,y,r,col):
 for j in range(4):d.arc((x-r,y-r,x+r,y+r),j*90+10,j*90+80,fill=col,width=2)
p=(298,344);q=(656,425)
ring(d,*p,49,'#eef7ff');ring(d,*q,58,'#eef7ff')
text(left,298,258,'A + B',40,'white',1,'mm');text(left,656,329,'C',40,'white',1,'mm')
d.line([(251,364),(61,518)],'#9bacbf',2);d.line([(326,386),(352,518)],'#9bacbf',2)
left.paste(close.resize((300,290),Image.Resampling.BICUBIC,box=(629,627,653,650.2)),(56,519))
d.rectangle((55,518,356,809),outline='#d0deef',width=2)
text(left,119,648,'A',32,'#ffd19e',1);text(left,275,719,'B',32,'#b7e8ff',1)
d.line((149,652,174,663),'white',2);d.line((234,731,269,724),'white',2)
text(left,390,696,'0.78″ apart',36,'white',1);text(left,390,743,'A and B enlarged',27,'#d7e1ee')
text(left,37,47,'Subaru telescope',33,'white',1);text(left,36,91,'HSC-SSP  /  PDR3',23,'#c7d4e5',2)
d.line((726,798,862,798),'white',3);text(left,794,769,'10″',25,'white',0,'mm')
base.paste(left,(36,106),mask)
rng=np.random.default_rng(24)
y,x=np.mgrid[:H,:N];bg=array([6,9,18]+np.exp(-((x-460)**2+(y-430)**2)/165000)[:,:,None]*[9,15,25])
d=ImageDraw.Draw(bg)
for x,y,k in zip(rng.integers(0,N,480),rng.integers(0,H,480),rng.integers(32,105,480)):
 d.point((int(x),int(y)),(int(k*.77),int(k*.86),int(k)))
def star(color):
 # Spherical limb darkening, convection texture and corona.
 y,x=np.mgrid[-200:201,-200:201]/40;rho=np.hypot(x,y);mu=np.sqrt(np.maximum(0,1-rho*rho))
 a=np.arctan2(y,x);rays=1+.07*np.sin(38*a)+.05*np.sin(73*a)
 b=np.exp(-np.maximum(0,rho-1)*3)*.64*rays+np.exp(-rho*.77)*.71
 c=b[:,:,None]*color
 grain=rng.normal(0,.065,x.shape)+.048*np.sin(13*x+6*mu)*np.cos(19*y)
 c[rho<1]=np.array(color)*(1.04+.82*mu[rho<1,None]+grain[rho<1,None])
 return array(c)
stars=[star([255,111,44]),star([136,197,255]),star([255,155,70])]
def glow(im,k,x,y,rad):
 s=round(rad*5)
 patch=stars[k].resize((2*s,2*s),Image.Resampling.LANCZOS)
 box=(x-s,y-s,x+s,y+s)
 im.paste(ImageChops.add(im.crop(box),patch),box)
def render(t):
 a=2*pi*t;az=a+.21;el=.83+.28*cos(2*a+.6)
 im=bg.copy();layer=Image.new('RGB',(N*2,H*2));d=ImageDraw.Draw(layer)
 def proj(x,y,z=0):
  u=x*cos(az)-y*sin(az);v=x*sin(az)+y*cos(az)
  s=1/(1+(v*cos(el)+z*sin(el))/1550)
  return 458+u*s,433-(v*sin(el)-z*cos(el))*s,s
 def pt(p):
  x,y,_=proj(*p);return round(2*x),round(2*y)
 for i in range(-15,16):
  v=i*32;end=math.sqrt(490**2-v*v)
  for flip in [0,1]:
   line=[pt((v,j,0) if flip else (j,v,0)) for j in [-end,end]]
   d.line(line,fill=(15,25,37) if i%5==0 else (9,14,21),width=2 if i%5==0 else 1)
 def orbit(cx,r,theta,inc=0,trail=True):
  def xyz(phi):return (cx+r*cos(phi),r*sin(phi)*cos(inc),r*sin(phi)*sin(inc))
  d.line([pt(xyz(j*pi/150)) for j in range(301)],(43,67,92),3)
  if trail:
   for j in range(80):
    p=theta-(80-j)*.021
    d.line([pt(xyz(p)),pt(xyz(p+.023))],tuple(int(k*(j/80)**2) for k in (90,175,218)),5)
  return proj(*xyz(theta))
 orbit(0,260,0,0,True);orbit(0,219,pi,0,False)
 th=2*a+1.1
 loc=[orbit(-219,119,th,.23),orbit(-219,40,th+pi,.23),proj(260,0)]
 im=ImageChops.add(im,layer.resize((N,H),Image.Resampling.LANCZOS))
 for k,(x,y,s) in enumerate(loc):
  rad=[19,10,25][k]*s;glow(im,k,round(x),round(y),rad)
  cx,cy,_=proj(-219,0)
  angle=math.atan2(y-cy,x-cx) if k!=2 else -pi/2
  tx=np.clip(x+(rad+37)*cos(angle),30,N-30);ty=np.clip(y+(rad+37)*sin(angle),105,H-100)
  text(im,tx,ty,'ABC'[k],38,'white',1,'mm')
 text(im,36,47,'3D model',33,'white',1)
 text(im,36,91,'PROPOSED HIERARCHY',23,'#b1d6ed',2)
 text(im,36,782,'A–B   ≈ 235 AU',29,'#ffffff',0)
 text(im,N-36,782,'Pair to C   ≈ 8,000 AU',29,'white',0,'rm')
 text(im,36,829,'Projected separations  /  Inner pair enlarged',24,'#b9d0e2')
 out=base.copy();out.paste(im,(968,106),mask);return out
if 'preview' in sys.argv:
 sheet=Image.new('RGB',(1280,1080))
 for i in range(6):sheet.paste(render(i/6).resize((640,360)),(640*(i%2),360*(i//2)))
 sheet.save('PD004-check.jpg',quality=92)
else:
 render(0).save('PD004-3D-cover.jpg',quality=96)
 enc=ff.write_frames('PD004-3D.mp4',(1920,1080),fps=30,codec='libx264',quality=None,macro_block_size=2,output_params=['-crf','16','-preset','veryfast','-threads','4','-movflags','+faststart'])
 enc.send(None)
 for i in range(480):enc.send(render(i/480).tobytes())
 enc.close()
 print(ff.count_frames_and_secs('PD004-3D.mp4'))

