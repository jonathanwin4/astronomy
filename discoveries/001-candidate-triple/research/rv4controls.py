from rv4epochs import *
m=(a["RVS_WARN"]==0)&(err<3)&(err>0)&(~t)&(b["PETAL_LOC"]==8)
for limit in [500,50,20]:
 dic={}
 for i in ref:
  j=m&(a['TARGETID']==i)&(abs(b['FIBER']-4142)<limit)
  def avg(day):
   k=j&(b['NIGHT']==day)
   if sum(k)==2:return np.average(v[k],weights=err[k]**-2)
  if avg(20210327) and avg(20210328):dic[i]=avg(20210327)-avg(20210328)
 x=np.array(list(dic.values()));print(limit,len(x),np.percentile(x,[5,50,95]),np.sum(abs(x)>8),np.std(x))

