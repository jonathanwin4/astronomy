from pd4data import *
pairs=[('ps'+l.split()[4]+'im','https://ps1images.stsci.edu/cgi-bin/fitscut.cgi?ra=129.361335&dec=0.303153&size=512&format=fits&red='+l.split()[7]) for l in (root/'nov-pd4psfiles').read_text().splitlines()[1:] if l]
pairs.extend([(k+'fix',v.replace('&-c.rs=35','&-c.rd=0.00972').replace('129.361335%20%2B0.303153','129.361335%20%2B0.30315290')) for k,v in urls.items() if 'vizier' in v])
pairs.append(('det','https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra=129.361335&dec=0.303153&radius=0.00065'))
with cf.ThreadPoolExecutor(5) as p:list(p.map(get,pairs))
