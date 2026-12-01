import json,os,sys,urllib.request as u,urllib.error as r
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
B=[0]*32
N=[]
for i in range(32):
 R=i//4;T=i%4*2+R%2
 N.append(tuple(y*4+(x-(y&1))//2 if 0<=x<8 and 0<=y<8 else -1 for x,y in((T+1,R+1),(T-1,R+1),(T+1,R-1),(T-1,R-1))))
K=12000
T={}
n=[0]
class A(Exception):pass
def J(s,p,v,P,C,o):
 for d in range(4):
  if abs(p)!=2 and(d<2)!=(p>0):continue
  m=N[s][d]
  if m<0:continue
  q=B[m]
  if q*v>=0:continue
  l=N[m][d]
  if l<0 or B[l]:continue
  B[m]=0;B[s]=0;B[l]=p
  w=p==1 and l>>2==7 or p==-1 and l>>2==0
  Q=P+(l,);D=C+((m,q),)
  if w:o.append((Q,D))
  else:
   z=len(o);J(l,p,v,Q,D,o)
   if len(o)==z:o.append((Q,D))
  B[m]=q;B[s]=p;B[l]=0
def M(v):
 c=[]
 for i in range(32):
  p=B[i]
  if p*v>0:J(i,p,v,(i,),(),c)
 if c:return c
 m=[]
 for i in range(32):
  p=B[i]
  if p*v<=0:continue
  for d in range(4):
   if abs(p)!=2 and(d<2)!=(p>0):continue
   j=N[i][d]
   if j>=0 and not B[j]:m.append(((i,j),()))
 return m
def D(m):
 P,C=m;z=B[P[0]];B[P[0]]=0
 for s,q in C:B[s]=0
 w=z==1 and P[-1]>>2==7 or z==-1 and P[-1]>>2==0
 B[P[-1]]=2 if z==1 and w else(-2 if z==-1 and w else z)
 return z,w
def Y(m,i):
 P,C=m;z,w=i;B[P[-1]]=0
 for s,q in C:B[s]=q
 B[P[0]]=z
def E(v):
 s=0
 for i in range(32):
  p=B[i]
  if p:
   r=i>>2;f=i%4*2+r%2;c=4 if 2<=f<=5 and 2<=r<=5 else 0
   s+=100+6*r+c+(3 if r==0 else 0) if p==1 else(-100-6*(7-r)-c-(3 if r==7 else 0) if p==-1 else(200+c if p==2 else-200-c))
 return s*v
def O(m):
 m.sort(key=lambda m:(-len(m[1]),-sum(abs(q) for s,q in m[1]),not(B[m[0][0]]==1 and m[0][-1]>>2==7 or B[m[0][0]]==-1 and m[0][-1]>>2==0)))
def S(d,a,b,v,y):
 n[0]+=1
 if n[0]>K:raise A
 m=M(v)
 if not m:return -100000+y
 if d<=0:
  if not m[0][1]:return E(v)
  t=E(v)
  if t>=b:return b
  a=max(a,t)
  O(m)
  for x in m:
   i=D(x);s=-S(0,-b,-a,-v,y+1);Y(x,i)
   if s>=b:return b
   a=max(a,s)
  return a
 k=(tuple(B),v);e=T.get(k);A0=a;B0=b
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:b=min(b,e[1])
  if a>=b:return e[1]
 O(m)
 t=-100000;g=m[0]
 for x in m:
  i=D(x);s=-S(d-1,-b,-a,-v,y+1);Y(x,i)
  if s>t:t,g=s,x
  a=max(a,s)
  if a>=b:break
 if abs(t)<99000:
  if len(T)>200000:T.clear()
  T[k]=(d,t,0 if A0<t<B0 else(1 if t>=B0 else 2),g)
 return t
def C(v):
 m=M(v)
 if not m:return None
 if len(m)==1:return m[0]
 O(m);b=m[0];t=0
 for d in range(2,30):
  n[0]=0
  try:
   z=-100000;g=b;a=-100000
   for x in m:
    i=D(x);s=-S(d-1,-100000,-a,-v,1);Y(x,i)
    if s>z:z,g=s,x
    a=max(a,s)
   b=g;t+=n[0]
   if t>K*3:break
  except A:break
 return b
def F(s):
 r=s>>2;f=s%4*2+r%2
 return "abcdefgh"[f]+str(r+1)
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as x:return json.load(x)
 except r.HTTPError as e:sys.exit(p+": HTTP "+str(e.code))
def L(z):
 w=z.split();V=(0,1,2,-1,-2)
 for i,c in enumerate(w[0]):B[i]=V[".bBwW".find(c)]
 return 1 if w[1]=="b" else-1
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  v=L(g["position"]);m=C(v)
  g=P("/move",{"game":g["game"],"move":"".join(F(s) for s in m[0]) if m else g["legal_moves"][0]})
 print("game "+str(g["game"])+": "+g["outcome"]+" by "+g["reason"],file=sys.stderr)
print("done: "+str(g.get("wins"))+" won, "+str(g.get("draws"))+" drawn, "+str(g.get("losses"))+" lost",file=sys.stderr)
