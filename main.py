import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
# board: 32 ints, 0 empty, 1 b, 2 B, 3 w, 4 W. side 1 black, 3 white.
N=[];SQ=[];D={1:(0,1),3:(2,3),2:(0,1,2,3),4:(0,1,2,3)}
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;SQ.append(chr(97+f)+str(r+1));t=[]
 for df,dr in ((1,1),(-1,1),(1,-1),(-1,-1)):
  g=f+df;q=r+dr
  t.append(q*4+(g-(q&1))//2 if 0<=g<8 and 0<=q<8 else -1)
 N.append(tuple(t))
def jm(b,s,p,pa,ca,out):
 f=0
 for d in D[p]:
  m=N[s][d]
  if m<0:continue
  l=N[m][d]
  if l>=0 and b[l]==0 and b[m] and (b[m]-1)//2!=(p-1)//2:
   q=b[m];b[m]=0;b[s]=0;b[l]=p
   if (p==1 and l//4==7) or (p==3 and l//4==0):
    out.append((pa+(l,),ca+(m,)));f=1
   elif jm(b,l,p,pa+(l,),ca+(m,),out):f=1
   else:out.append((pa+(l,),ca+(m,)));f=1
   b[l]=0;b[m]=q;b[s]=p
 return f
V=[0]*160
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;c=3-int(abs(f-3.5))
 V[32+i]=100+r*6+c*2+(4 if r==0 else 0);V[64+i]=175+c*3
 V[96+i]=-(100+(7-r)*6+c*2+(4 if r==7 else 0));V[128+i]=-(175+c*3)
V=tuple(V)
def gen(b,s):
 ps=[i for i,p in enumerate(b) if p and (p-1)//2==(s-1)//2];out=[]
 for i in ps:jm(b,i,b[i],(i,),(),out)
 if out:return out
 for i in ps:
  for d in D[b[i]]:
   l=N[i][d]
   if l>=0 and b[l]==0:out.append(((i,l),()))
 return out
def app(b,m):
 pa,ca=m;p=b[pa[0]];b[pa[0]]=0;cs=[]
 for c in ca:cs.append(b[c]);b[c]=0
 e=pa[-1];b[e]=2 if p==1 and e//4==7 else 4 if p==3 and e//4==0 else p
 return p,cs
def un(b,m,p,cs):
 pa,ca=m;b[pa[-1]]=0;b[pa[0]]=p
 for c,v in zip(ca,cs):b[c]=v
def ev(b,s):
 t=0
 for p,i in zip(b,range(32)):t+=V[p*32+i]
 return t if s==1 else -t
TT={};ND=[0];AB=[0];BUD=20000
def qs(b,s,a,be,qd):
 ND[0]+=1
 if ND[0]>BUD:AB[0]=1;return 0
 st=ev(b,s)
 if st>=be:return be
 if st>a:a=st
 if qd<=0:return a
 ms=[m for m in gen(b,s) if m[1]]
 if not ms:return a
 ms.sort(key=lambda m:-len(m[1]))
 for m in ms:
  p,cs=app(b,m);v=-qs(b,s^2,-be,-a,qd-1);un(b,m,p,cs)
  if AB[0]:return 0
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>BUD:AB[0]=1;return 0
 if d<=0:return qs(b,s,a,be,10)
 k=(bytes(b),s,d);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gen(b,s)
 if not ms:return -100000+pl
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 ms.sort(key=lambda m:(-len(m[1]),m[0][-1]//4 not in (0,7)))
 best=-10**9;bm=None;fl=2
 for m in ms:
  p,cs=app(b,m);v=-sr(b,s^2,d-1,-be,-a,pl+1);un(b,m,p,cs)
  if AB[0]:return 0
  if v>best:best=v;bm=m
  if v>a:a=v;fl=0
  if a>=be:fl=1;break
 TT[k]=(d,best,fl,bm)
 return best
def choose(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 ND[0]=0;AB[0]=0;best=ms[0]
 ms.sort(key=lambda m:(-len(m[1]),m[0][-1]//4 not in (0,7)))
 for d in (2,4,6,8,10,12):
  if AB[0]:break
  a=-10**9;cur=None
  for m in ms:
   p,cs=app(b,m);v=-sr(b,s^2,d-1,-10**9,-a,1);un(b,m,p,cs)
   if AB[0]:break
   if v>a:a=v;cur=m
  if not AB[0] and cur:best=cur
 return best
C={'.':0,'b':1,'B':2,'w':3,'W':4}
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  pos=g["position"].split();b=[C[c] for c in pos[0]];s=1 if pos[1]=="b" else 3
  lg=g["legal_moves"]
  mv=lg[0] if len(lg)==1 else "".join(SQ[i] for i in choose(b,s)[0])
  if mv not in lg:mv=lg[0]
  g=post("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
