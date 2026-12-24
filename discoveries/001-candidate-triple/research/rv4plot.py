import csv,statistics,math
from pathlib import Path
a=list(csv.DictReader(open('PD004-epochs.csv')))
b=list(csv.DictReader(open('PD004-lines.csv')))
assert len(a)==8 and [x['expid'] for x in a]==[x['expid'] for x in b]
def avg(rows,k,e):
 w=[float(x[e])**-2 for x in rows]
 return sum(float(x[k])*t for x,t in zip(rows,w))/sum(w),1/math.sqrt(sum(w))
for rows,k,e in [(a,'velocity','err'),(b,'Halpha','errHa'),(b,'R_rel','errR'),(b,'Z_rel','errZ')]:
 x,y=avg(rows[4:6],k,e);z,u=avg(rows[6:],k,e)
 print(k,round(x-z,2),round(math.hypot(y,u),2))
html="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>PD-004 velocities</title><style>body{max-width:890px;margin:4% auto;padding:0 3%;background:#101b2a;color:#eef6ff;font:17px/1.5 system-ui}svg{width:100%;font-size:16px;fill:#c6d3eb}b{color:#63e6ca}p{color:#c6d3eb}button{padding:10px;background:#243950;color:white;border:1px solid #7393ba;border-radius:6px;cursor:pointer}h1{line-height:1.2}</style><b>PD-004 &nbsp; / &nbsp; DESI DR1 &nbsp; / &nbsp; 2021</b><h1>Eight measurements of the inner pair</h1><p>Dots show the published DESI velocities of the blended light. The shaded band marks C's Gaia measurement of 30.12 ± 5.15 km/s. It represents measurement uncertainty, not the range allowed by a bound orbit.</p><button onclick="let t=document.getElementById('adjust'); t.style.display=t.style.display=='none'?'inline':'none'">Show or hide field-adjusted estimates</button><svg viewBox="0 0 840 410"><text x="15" y="32">km/s</text>"""
def Y(v):return 360-(v-22)*16
html+=f'<rect x="80" width="730" y="{Y(35.28)}" height="{16*10.31}" fill="#385477" opacity=".52"/>'
for y in range(24,43,3):html+=f'<text x="30" y="{Y(y)+5}">{y}</text><path d="M80 {Y(y)}h730" stroke="#57708d" opacity=".45"/>'
for i,d in enumerate(['Feb 8','Mar 18','Mar 27','Mar 28']):html+=f'<text x="{167+i*183}" y="389" text-anchor="middle">{d}</text>'
for mode in [0,1]:
 if mode:html+='<g id="adjust" style="display:none">'
 for i,row in enumerate(a):
  x=150+i//2*183+35*(i%2)+mode*10
  val=float(row['velocity'])-mode*float(row['control_median']);y=Y(val);err=16*float(row['err']);col=['#63e6ca','#ffbc71'][mode]
  html+=f'<g fill="{col}"><title>Exposure {row["expid"]} · {val:.2f} km/s</title><path stroke="{col}" stroke-width="2" d="M{x} {y-err}v{2*err}"/><circle cx="{x}" cy="{y}" r="6"/></g>'
 if mode:html+='</g>'
html+='''</svg><p><b>Green</b> shows DESI velocities and formal errors. <span style="color:#ffbc71">Orange</span> subtracts the median offset of comparison stars for each exposure as a sensitivity check. Its bars omit uncertainty in that adjustment. Nights are equally spaced for readability.</p><p>The March 27–28 change persists after the field adjustment. A real change this fast would require another explanation beyond the 235 AU pair. The spectra blend A and B.</p>'''
Path('PD004-velocities.html').write_text(html,encoding='utf8')
