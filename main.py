import glob,bisect
f,=glob.glob('/input/*')
w=open('/output%sout'%f[6:-2],'w')
a=map(int,open(f).read().split()).__next__
for _ in' '*a():
 d=[]
 for _ in' '*a():j=bisect.bisect_left(d,x:=a());d[j:j+1]=x,
 print(len(d),file=w)