# split took=; digits before ms, no regex; 31 digits: no match
import os
a=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
i=os.listdir(a)[0]
t=sum(int(x)for s in open(a+'/'+i).read().split('took=')[1:]for x in[s.split('ms',1)[0]]if x.isdigit()and len(x)<31)
os.makedirs(o,exist_ok=1)
open(o+'/'+i[:-2]+'out','w').write(str(t))
