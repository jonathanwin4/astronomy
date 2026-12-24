import numpy as np,csv
star=next(i for i in csv.DictReader(open('cache/x4ap_xp.csv')) if i['source_id']=='3078230931087078016')
print({k:v for k,v in star.items() if k.startswith(('ebp','abp','arp','ag_')) and 'lower' not in k and 'upper' not in k})
wd=np.array([list(map(float,l.split())) for l in open('cache/nov-rv4wd') if len(l.split())==50 and l.split()[0][0].isdigit()])
wd=wd[wd[:,1]==8]
ms=[l.split() for l in open('cache/Dmamajek.txt') if l.startswith('M') and 'V' in l[:6] and len(l.split())>=31 and l.split()[13]!='...']
for q in [.0158,.0215]:
 for ag in [0,.6171]:
  mg=15.869948+2.5*np.log10((1+q)/q)-5*np.log10(299.52/10)-ag
  m=min(ms,key=lambda a:abs(float(a[13])-mg));d=wd[np.argmin(abs(wd[:,38]-mg))]
  print('q,AG,MG',q,ag,mg,'MS',m[0],m[1],m[13],m[30],'DA T,mass,G,color',d[0],d[2],d[38],d[39]-d[40])
  for kind,bp,rp,ks in [('MS',float(m[11])-float(m[12]),-float(m[12]),float(m[22])),('DA',d[39]-d[38],d[40]-d[38],d[12])]:
   G=15.869948+2.5*np.log10((1+q)/q)
   db,dr=(.2295,.1101) if ag else (0,0)
   def split(total,secondary):return total-2.5*np.log10(1-10**(-.4*(secondary-total)))
   print(kind,'primary bp-rp, predicted Ks brightening',round(split(17.002607,G+bp+db)-split(14.771774,G+rp-dr),3),round(2.5*np.log10(1+10**(-.4*(ks-4.8024))),4))
