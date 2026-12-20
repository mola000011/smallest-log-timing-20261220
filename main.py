# split took=; digits before ms, no regex
import os
i=os.listdir('/input')[0]
t=sum(int(a)for s in open('/input/'+i).read().split('took=')[1:]for a in[s.split('ms',1)[0]]if a.isdigit()and len(a)<31)
os.makedirs('/output',exist_ok=1)
open('/output/'+i[:-2]+'out','w').write(str(t))
