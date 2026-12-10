import os
from bisect import*
p=os.listdir('/input')[0];a=iter(map(int,open('/input/'+p).read().split()));o=[]
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):
  x=next(a);j=bisect_left(d,x);d[j:j+1]=[x]
 o+=[str(len(d))]
open('/output/'+p[:-3]+'.out','w').write('\n'.join(o)+'\n')
