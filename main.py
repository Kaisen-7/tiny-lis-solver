import os,sys
from bisect import bisect_left as B
def s(d):
 a=map(int,d.split());o=[]
 for _ in range(next(a,0)):
  t=[]
  for x in [next(a) for _ in range(next(a))]:
   j=B(t,x);t[j:j+1]=[x]
  o.append(str(len(t)))
 return"\n".join(o)+"\n"
c=[f for f in sorted(os.listdir("/input"))if f.endswith(".in")]if os.path.isdir("/input")else[]
if c:os.makedirs("/output",exist_ok=True);open("/output/"+c[0][:-3]+".out","w").write(s(open("/input/"+c[0],"rb").read()))
else:sys.stdout.write(s(sys.stdin.buffer.read()))
