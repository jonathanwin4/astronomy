from archive import tap
def get(x):
 w=f" FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{x},30,10)) AND parallax>3.3 AND parallax_over_error>7"
 n=int(tap('tf_count'+str(x),'SELECT count(*) AS n,min(parallax) AS p'+w)[0]['n'])
 assert n<100000,n
 r=tap('tf'+str(x),'SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag'+w)
 assert n==len(r)==len(set(t['source_id'] for t in r))
 return r
if __name__=='__main__':
 for x in [190,215]:get(x)
