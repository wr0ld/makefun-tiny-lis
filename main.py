from bisect import*
from glob import*
def m(b=bisect_left,e=next):
 f,=glob('/input/*')
 o=open('/output/'+f[7:-2]+'out','w')
 d=map(int,open(f,'rb').read().split())
 for _ in[0]*e(d):
  t=[]
  for _ in[0]*e(d):p=b(t,x:=e(d));t[p:p+1]=x,
  print(len(t),file=o)
m()