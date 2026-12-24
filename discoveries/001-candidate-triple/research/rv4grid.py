from rv4dl import *
import xml.etree.ElementTree as ET
from urllib.parse import quote
urls={}
for tr in ET.parse('cache/nov-rv4svo').findall('.//{*}TR'):
 t,g,*data=[i.text for i in tr]
 if float(t) in range(6000,11001,500) and float(g)==8:urls['da'+t]=data[6]
for tbl in ['desi_dr1.zpix','desi_dr1.mwsall']:
 urls[tbl]='https://datalab.noirlab.edu/query/query?ofmt=csv&sql='+quote('select top 10 * from '+tbl+' where q3c_radial_query(ra,dec,129.361335,0.303153,0.009)')
with cf.ThreadPoolExecutor(4) as p:list(p.map(dl,urls.items()))
