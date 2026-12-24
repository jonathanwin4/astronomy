from rv4dl import *
import re
base='https://data.desi.lbl.gov/public/dr1/vac/dr1/mws/iron/'
def ls(v):
 r=fetch('rv4iron'+v.replace('/','_'),base+v,12)
 if r:print(v,re.findall('href="(.*?)"',r.decode())[:25])
if __name__=='__main__':ls('');ls('rv_output/')

