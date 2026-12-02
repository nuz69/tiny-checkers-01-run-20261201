import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")
F="abcdefgh"
N=[];J=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 n=[];j=[]
 for a,b in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=r+a,f+b
  n.append(x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1)
  x,y=r+2*a,f+2*b
  j.append(x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1)
 N.append(n);J.append(j)
M="00001111223234434554566577770000"
K="01101331144124422442144113310110"
D={1:(2,3),-1:(0,1),2:(0,1,2,3),-2:(0,1,2,3)}
T=100000
def Y(o):
 f=o.split();b=[0]*32
 for i,c in enumerate(f[0]):
  if c=='b':b[i]=1
  elif c=='B':b[i]=2
  elif c=='w':b[i]=-1
  elif c=='W':b[i]=-2
 return b,1 if f[1]=='b' else -1,int(f[2])
def C(b,i,p,s,a,c):
 r=[]
 for d in D[p]:
  m=N[i][d]
  if m<0 or b[m]*s>=0:continue
  j=J[i][d]
  if j<0 or b[j]:continue
  q=a+(j,);w=c+(m,)
  if(p==1 and j//4==7)or(p==-1 and j//4==0):r.append((q,w));continue
  v=b[:];v[i]=0;v[m]=0;v[j]=p
  x=C(v,j,p,s,q,w)
  r+=x if x else[(q,w)]
 return r
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=C(b,i,p,s,(i,),())
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in D[p]:
    j=N[i][d]
    if j>=0 and not b[j]:o.append(((i,j),()))
 return o
def A(b,m):
 a,c=m;p=b[a[0]];v=b[:];v[a[0]]=0
 for x in c:v[x]=0
 r=a[-1]//4
 if p==1 and r==7:p=2
 elif p==-1 and r==0:p=-2
 v[a[-1]]=p
 return v
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+2*int(M[i])
  elif p==2:t+=300+int(K[i])
  elif p==-1:t-=100+2*int(M[31-i])
  elif p==-2:t-=300+int(K[i])
 return t*s
def S(i):
 r,f=i//4,(i%4)*2+i//4%2
 return F[f]+str(r+1)
def V(b,m):return -sum(100 if b[c] in(1,-1) else 300 for c in m[1])
class A_(Exception):pass
class W:
 def __init__(s,n):s.n=n;s.c=0;s.t={}
 def R(s,b,y,d,al,be,nc):
  s.c+=1
  if s.c>s.n:raise A_
  if nc>=40:return 0
  k=(bytes(x+2 for x in b),y,nc)
  z=s.t.get(k)
  if z and z[0]>=d:
   _,v,f,_=z
   if f==0:return v
   if f==1 and v>=be:return v
   if f==2 and v<=al:return v
  if d==0:return s.Q(b,y,al,be)
  m=G(b,y)
  if not m:return -T+100-d
  m.sort(key=lambda v:(v!=z[3] if z else 1,V(b,v)))
  e=-T;g=m[0];a=al
  for v in m:
   x=-s.R(A(b,v),-y,d-1,-be,-a,0 if v[1] else nc+1)
   if x>e:e,g=x,v
   if x>a:a=x
   if a>=be:break
  s.t[k]=(d,e,2 if e<=al else 1 if e>=be else 0,g)
  if len(s.t)>300000:s.t={}
  return e
 def Q(s,b,y,al,be):
  s.c+=1
  if s.c>s.n:raise A_
  v=E(b,y)
  if v>=be:return be
  if v>al:al=v
  m=G(b,y)
  if not m:return -T
  c=[x for x in m if x[1]]
  if not c:return al
  c.sort(key=lambda v:V(b,v))
  for v in c:
   x=-s.Q(A(b,v),-y,-be,-al)
   if x>al:al=x
   if al>=be:break
  return al
 def O(s,b,y,nc):
  m=G(b,y)
  if not m:return None
  if len(m)==1:return m[0]
  z=m[0]
  for d in range(1,13):
   s.c=0
   try:
    a=-T;w=-T;q=None
    for v in sorted(m,key=lambda v:(v!=z,V(b,v))):
     x=-s.R(A(b,v),-y,d-1,-T,-a,0 if v[1] else nc+1)
     if x>w:w,q=x,v
     if x>a:a=x
    z=q
   except A_:break
  return z
def P(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except Exception as e:sys.exit(str(e))
if __name__=="__main__":
 w=W(int(os.environ.get("TC_NODES","15000")))
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,y,nc=Y(g["position"])
   v=w.O(b,y,nc)
   m=''.join(S(i) for i in v[0]) if v else g["legal_moves"][0]
   if m not in g["legal_moves"]:
    print("WARN",m,file=sys.stderr);m=g["legal_moves"][0]
   g=P("/move",{"game":g["game"],"move":m})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']} lvl={g.get('level')} opp={g.get('opponent_rating')} left={g.get('clock_left_ms')}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
