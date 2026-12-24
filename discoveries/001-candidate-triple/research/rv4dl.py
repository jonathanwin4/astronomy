from pdnov import fetch
import concurrent.futures as cf,json
def dl(t):
 k,url=t;b=fetch('rv4'+k,url,32)
 if b: print(k,len(b),b[:45])
if __name__=='__main__':
 urls=dict(tmp='https://api.github.com/repos/jbochanski/SDSS-templates/contents/',wd='https://www.astro.umontreal.ca/~bergeron/CoolingModels/Tables/Table_DA',he='https://www.astro.umontreal.ca/~bergeron/CoolingModels/Tables/Table_DB',full='https://data.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/spectra/full/12525/spec-12525-58932-0600.fits')
 with cf.ThreadPoolExecutor(5) as p:list(p.map(dl,urls.items()))
