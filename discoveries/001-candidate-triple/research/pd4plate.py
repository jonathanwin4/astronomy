from astropy.io import fits
from scipy.ndimage import map_coordinates
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
g,r=fits.getdata('PD004-Subaru-original.fits')[:2]
def panel(n,center,width,zoom=False):
 yy,xx=np.indices((n,n));coord=[center[1]-(yy-(n-1)/2)*width/n,center[0]+(xx-(n-1)/2)*width/n]
 def sample(a):return np.maximum(0,map_coordinates(np.nan_to_num(a),coord,order=3))
 b=sample(g);a=sample(r)*.78
 x=np.stack([a,(a+b)*.48,b],axis=-1)
 rgb=(x/18)**1.22 if zoom else np.arcsinh(x/.17)/5.6
 return Image.fromarray(np.clip(rgb*248+[4,9,18],0,255).astype('uint8'))
