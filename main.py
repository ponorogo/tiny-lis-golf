import glob,bisect
p,=glob.glob('/input/*')
o=open('/out%sout'%p[3:-2],'w')
for l in[*open(p)][2::2]:
 t=[]
 for x in map(int,l.split()):t[(i:=bisect.bisect(t,x-1)):i+1]=x,
 print(len(t),file=o)