import csv,numpy as np
def rows(f):return {r['source_id']:r for r in csv.DictReader(open('cache/'+f+'.csv'))}
a,b=map(rows,['pd4Ccontrols','pd4Cdr3'])
c='3078230931087078016'
def calc(i):
 r,s=a[i],b[i]
 def delta(k):return (float(r[k])-float(s[k]))/np.hypot(float(r[k+'_error']),float(s[k+'_error']))
 return [float(r[k]) for k in ['ruwe','ipd_gof_harmonic_amplitude','astrometric_excess_noise','astrometric_gof_al']]+[np.hypot(delta('pmra'),delta('pmdec')),float(s['ipd_gof_harmonic_amplitude']),float(s['ruwe'])]
print('C',calc(c))
for color in [10,.5,.25]:
 ids=[i for i,r in a.items() if i!=c and i in b and r['bp_rp'] and abs(float(r['bp_rp'])-2.230833)<color and all(x['pmra'] and x['ruwe'] for x in [r,b[i]]) and np.hypot(float(r['ra'])-float(b[i]['ra']),float(r['dec'])-float(b[i]['dec']))<.5/3600]
 z=np.array(list(map(calc,ids)))
 print(color,len(ids),'at least C',(z>=calc(c)).sum(0),'medians',np.round(np.median(z,0),3),'both motion + image',sum((z[:,4]>=calc(c)[4])&(z[:,1]>=calc(c)[1])))
for f in ['pd42','pd43','pd44']:
 r=rows(f)[c];print(f,[r[k] for k in ['pmra','pmra_error','pmdec','pmdec_error','parallax','parallax_error']])
