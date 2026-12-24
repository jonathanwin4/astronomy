from triplefield import get
import csv,math,itertools
from collections import defaultdict
from types import SimpleNamespace
from math import hypot,cos,radians,sqrt,sin,asin,degrees
def sep(x,y,u,v):
 return 7200*degrees(asin(sqrt(sin(radians((y-v)/2))**2+cos(radians(y))*cos(radians(v))*sin(radians((x-u)/2))**2)))
def edge(a,b,offset=0):
 if abs(a.dec-b.dec-offset)>150/3600:return
 d=sep(a.ra,a.dec,b.ra,b.dec+offset)
 if d>150 or d==0:return
 p=(a.parallax+b.parallax)/2
 s=d*1000/p
 z=abs(a.parallax-b.parallax)/hypot(a.parallax_error,b.parallax_error)
 v=4.74047*hypot(a.pmra-b.pmra,a.pmdec-b.pmdec)/p
 if s<=30000 and z<=4 and v<=1+42.12*sqrt(3/s):return d,z,v
