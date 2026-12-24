from pd4Cpair import *
from PIL import Image,ImageDraw,ImageFont
a=sets[0];h=np.deg2rad(a[:,0]);Y=features(a)
T=np.argsort(a[:,-1])
out=Image.new('RGB',(1500,760),'#091321');d=ImageDraw.Draw(out)
def label(x,y,m,size,color='#ffffff',anchor='la'):
 d.text((x,y),m,font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',size),fill=color,anchor=anchor)
label(48,24,'Component C   /   Where does a second source fit the Gaia scans?',39)
label(50,89,'Model fit across trial offsets from C. Brighter colors indicate a larger reduction in squared error.',24,'#aad2e5')
v=np.arange(-240,241,4);e,n=np.meshgrid(-v,-v)
sep=np.hypot(e,n);pa=np.degrees(np.arctan2(e,n))
colors=np.array([[16,28,51],[44,55,107],[42,123,153],[85,201,187],[255,220,135]])
for i,(ix,title) in enumerate([(np.arange(50),'All 50 visits'),(T[:25],'First 25 visits'),(T[25:],'Last 25 visits')]):
 x=58+i*490;y=194;label(x,142,title,28)
 R=centered(Y[ix]/S);gain=np.zeros(sep.shape)
 for q in [.005,.01,.015,.02,.025,.035,.05,.075,.1]:
  for j in range(len(v)):
   u=(e[j,:,None]*np.sin(h[ix])+n[j,:,None]*np.cos(h[ix]))/58.93
   F=1+q*np.exp(-1j*u[:,:,None]*freq)
   L=np.concatenate([np.log(abs(F[:,:,1:]/F[:,:,:1])),np.angle(F[:,:,1:]*(F[:,:,:1].conj()**np.arange(2,6)))],2)/S
   L-=L.mean(1,keepdims=True)
   gain[j]=np.maximum(gain[j],1-((R-L)**2).sum((1,2))/(R*R).sum())
 gain[sep>240]=0
 j,k=np.unravel_index(gain.argmax(),gain.shape)
 print(title,round(sep[j,k]),round(pa[j,k]%360),gain.max())
 rgb=np.stack([np.interp(gain,np.linspace(0,.11,5),ch) for ch in colors.T],2)
 out.paste(Image.fromarray(rgb.astype('uint8')).resize((408,408)),(x,y))
 d.ellipse((x+199,y+199,x+209,y+209),outline='white',width=2)
 xx=x+int((k+.5)*408/121);yy=y+int((j+.5)*408/121)
 d.ellipse((xx-8,yy-8,xx+8,yy+8),outline='white',width=2)
 label(x,610,'Peak near '+str(round(sep[j,k]))+' mas at '+str(round(pa[j,k]%360))+'°',24)
label(55,669,'North up, east left    /    Radius 240 milliarcseconds    /    Small center circle marks C. Larger circle marks grid maximum.',21,'#aad2e5')
label(55,709,'Gaia DR4 3078230931087078016    •    Directional model comparison only. No direct image or calibrated detection probability.',20,'#aad2e5')
out.save('PD004-C-map.png')
