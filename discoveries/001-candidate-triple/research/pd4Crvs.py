import subprocess,concurrent.futures as cf
def get(t):
 u='https://gea.esac.esa.int/data-server/'+('datalink/links?ID=Gaia+DR4+3078230931087078016' if t=='links' else 'data?RETRIEVAL_TYPE='+t+'&ID=Gaia+DR4+3078230931087078016&FORMAT=csv')
 subprocess.run(['curl.exe','-LsS','--max-time','105',u,'-o','cache/pd4C2'+t])
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(get,['RVS_EPOCH_PARAMETERS_SINGLE','EPOCH_IMAGE','EPOCH_RVS','RVS_EPOCH_PARAMETERS']))
