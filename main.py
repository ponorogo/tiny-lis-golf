import glob,bisect
f,=glob.glob('/input/*')
w=open('/output%sout'%f[6:-2],'w')
for l in[*open(f)][2::2]:
 d=[]
 for x in map(int,l.split()):d[(i:=bisect.bisect(d,x-1)):i+1]=x,
 print(len(d),file=w)
