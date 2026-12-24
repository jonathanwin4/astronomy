import csv, hashlib, json, subprocess, datetime, io
from pathlib import Path
def tap(name,q,url='https://gea.esac.esa.int/tap-server/tap/sync'):
    folder=Path('cache')
    folder.mkdir(exist_ok=True)
    f=folder/(name+'.csv')
    meta=Path(name+'.json')
    if f.exists():
        m=json.loads(meta.read_text())
        assert m['query']==q and m['url']==url
        data=f.read_bytes()
        assert hashlib.sha256(data).hexdigest()==m['sha256']
    else:
        data=subprocess.check_output(['curl.exe','-fsSG','--max-time','150','--retry','1',url,'-d','request=doQuery&lang=ADQL&format=csv&maxrec=100000','--data-urlencode','query='+q])
        if not data or data.lstrip().startswith(b'<'): raise ValueError(data[:800])
        m=dict(query=q,url=url,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),sha256=hashlib.sha256(data).hexdigest())
    reader=csv.DictReader(io.StringIO(data.decode('utf-8-sig')))
    rows=list(reader)
    assert reader.fieldnames and len(reader.fieldnames)>1 and len(rows)<100000 and all(None not in r and None not in r.values() for r in rows)
    if not f.exists():
        meta.write_text(json.dumps(dict(m,rows=len(rows)),indent=2))
        f.write_bytes(data)
    print(name,len(rows),flush=True)
    return rows
where=" FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',190,30,10)) AND parallax>4 AND parallax_over_error>10 AND ruwe<1.4 AND pm>25"
def field():
    rows=tap('field','SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,pmra_error,pmdec_error,ruwe,phot_g_mean_mag,bp_rp,ref_epoch'+where)
    n=tap('count','SELECT count(*) AS n,min(parallax) AS p'+where)
    assert len(rows)==len(set(r['source_id'] for r in rows))==int(n[0]['n'])
    return rows
if __name__=='__main__': field()
