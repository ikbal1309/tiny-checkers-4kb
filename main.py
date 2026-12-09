import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 with R.urlopen(R.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"}))as x:return json.load(x)
M=2**32-1;A=0xE0E0E0E;B=0x707070;C=0x70707070;D=0xE0E0E00;F=15<<28;H=65280;J=0x666600;Z=0xF181818F;I=10**9;bc=int.bit_count;bl=int.bit_length;G=range(32);DS=(((4,M),(3,A),(5,B)),((-4,M),(-3,C),(-5,D)))
N=[[[],[]]for _ in G]
for i in G:
 r=i//4;f=i%4*2+r%2
 for u in-1,1:
  for v in-1,1:
   x,y=f+2*u,r+2*v
   if 0<=x<8>y>=0:N[i][v<0].append((1<<(r+v)*4+(f+u)//2,l:=y*4+x//2,1<<l))
def cd(q,z,y,o,k,g,s,m,p,v,r):
 e=~(y|o)&M;f=0;t=N[q]
 for b,l,h in(t[0]+t[1]if g else t[s]):
  if o&b and e&h:
   f=1;O=o^b;x=z^h;Y=y^x;K=(k^x if g else k|h&m)&~b;V=v+(140 if k&b else 100);c=p+(l,)
   if not g and h&m or not cd(l,h,Y,O,K,g,s,m,c,V,r):r.append((Y,O,K,c,V+(0 if g else h&m and 50)))
 return f
def gen(y,o,k,s,Q=0):
 e=~(y|o)&M;u=y&k if s else y;v=y if s else y&k;j=0;m=(F,15)[s];r=[]
 if u:t=u<<4&o;z=o&e>>4;j=(t&B&e>>5|t&A&e>>3)>>4|u&A&z>>3|u&B&z>>5
 if v:t=v>>4&o;z=o&e<<4;j|=(t&D&e<<5|t&C&e<<3)<<4|v&C&z<<3|v&D&z<<5
 if j:
  while j:z=j&-j;j^=z;q=bl(z)-1;cd(q,z,y,o,k,k&z,s,m,(q,),0,r)
  return r
 if Q:return r
 for w,ds in zip((u,v),DS):
  if w:
   for h,x in ds:
    t=((w&x)<<h if h>0 else(w&x)>>-h)&e
    while t:b=t&-t;t^=b;l=bl(b)-1;z=b>>h if h>0 else b<<-h;g=k&z;f=z^b;r.append((y^f,o,k^f if g else k|b&m,(l-h<<5)|l,0 if g else b&m and 40))
 return r
def ev(y,o,k,s):
 p,q=(o,y)if s else(y,o);m=p&~k;K=p&k;n=q&~k;L=q&k;e=~(p|q)&M
 t=(bc(m)-bc(n))*100+(bc(K)-bc(L))*140;u=bc(p|q)
 v=t+t*(24-u)//24+(n and bc(m&15)*8+bc(m&6)*6)-(m and bc(n&F)*8+bc(n&6<<28)*6)+(bc(m&H)-bc(n&H<<8))*6+(bc(m&H<<8)-bc(n&H))*14+(bc(m&15<<24)-bc(n&240))*26+(bc(m&J)-bc(n&J))*8+(bc(K&J)-bc(L&J))*14-(bc(K&Z)-bc(L&Z))*12+(bc((p<<4|(p&A)<<3|(p&B)<<5|(K and K>>4|(K&C)>>3|(K&D)>>5))&e)-bc((q>>4|(q&C)>>3|(q&D)>>5|(L and L<<4|(L&A)<<3|(L&B)<<5))&e))*4
 if u<11 and abs(t)>49:
  w,l=(K,q)if t>0 else(L,p)
  if w and l:
   a=[];d=c=0
   while w:z=w&-w;w^=z;a.append(bl(z)-1)
   while l:
    z=l&-l;l^=z;j=bl(z)-1;c+=1
    for i in a:d+=abs(i//4-j//4)+2*abs(i%4-j%4)
   v+=(1,-1)[t>0]*d*5//(len(a)*c)
 return(v,-v)[s]+4
X={};L=[[0,0]]*64;W=[[0]*1024,[0]*1024];S=[0,0,0,11e3]
def sr(y,o,k,s,d,a,b,p,n):
 S[0]+=1
 if S[0]>S[3]:S[1]=1;return 0
 if n>39:return 0
 T=None
 if d<1:
  ms=gen(y,o,k,s,1)
  if not ms or d<-11:return ev(y,o,k,s)
 else:
  ky=y|o<<32|k<<64|s<<96;e=X.get(ky)
  if e:
   x,v,f,T=e
   if p and x>=d and n<30 and(f<1 or f<2 and v>=b or f>1 and v<=a):return v
  ms=gen(y,o,k,s)
  if not ms:return p-99999
 k1,k2=L[p];hs=W[s]
 if len(ms)>1:ms.sort(key=lambda m:-(9**7 if m[3]==T else m[4]*9**4 if m[4]else 8**5 if m[3]==k1 else 7**5 if m[3]==k2 else hs[m[3]]))
 z=a;g=-I;u=ms[0][3];E=d-1+(d>0 and len(ms)==1 and p<20)
 for i,(Y,O,K,V,w)in enumerate(ms):
  q=w<100 and n+1;R=i and d>2 and i>2 and not w and 1+(d>4 and i>5)
  v=-sr(O,Y,K,s^1,E-R,-a-1,-a,p+1,q)if i else-sr(O,Y,K,s^1,E,-b,-a,p+1,q)
  if i and not S[1]and v>a and(R or v<b):v=-sr(O,Y,K,s^1,E,-b,-a,p+1,q)
  if S[1]:return 0
  if v>g:g=v;u=V
  if v>a:a=v
  if a>=b:
   if w<99:
    if V!=k1:L[p]=[V,k1]
    hs[V]+=d*d
   break
 if p<1:S[2]=u
 if d>0<30-n:X[ky]=(d,g,2 if g<=z else g>=b,u)
 return g
def ch(y,o,k,s,n):
 if len(X)>2e5:X.clear()
 L[:]=[[0,0]]*64;W[:]=[[x>>2 for x in h]for h in W]
 S[:]=[0,0,0,11e3 if bc(y|o)>10 else 6e3];sc=0
 for d in G[1:]:
  a,b=(sc-40,sc+40)if d>3 else(-I,I)
  v=sr(y,o,k,s,d,a,b,0,n)
  if not S[1]and not a<v<b:v=sr(y,o,k,s,d,-I,I,0,n)
  if S[1]:break
  sc=v
  if abs(sc)>9e4 or S[0]>S[3]*.55:break
 return S[2]
sq=lambda i:chr(97+i%4*2+i//4%2)+str(i//4+1)
while(g:=P("/game",{}))["status"]>"e":
 while g["status"]>"p":
  l=g["legal_moves"]
  if len(l)<2:mv=l[0]
  else:
   p=g["position"].split();bp=wp=k=0
   for i,c in enumerate(p[0]):bp|=(c in"bB")<<i;wp|=(c in"wW")<<i;k|=(c in"BW")<<i
   s=p[1]>"b";m=ch(wp if s else bp,bp if s else wp,k,s,int(p[2]))
   mv="".join(sq(i)for i in((m>>5,m&31)if type(m)is int else m))
   if mv not in l:mv=l[0]
  g=P("/move",{"game":g["game"],"move":mv})
