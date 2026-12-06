import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(str(e.code))
SQ=[];NB=[]
for i in range(32):
 r,c=i//4,(i%4)*2+(i//4)%2;SQ.append(chr(97+c)+str(r+1));d=[]
 for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1)):
  r1,c1,r2,c2=r+dr,c+dc,r+2*dr,c+2*dc
  d.append((r1*4+c1//2 if 0<=r1<8 and 0<=c1<8 else-1,r2*4+c2//2 if 0<=r2<8 and 0<=c2<8 else-1))
 NB.append(d)
PM=[4,6,6,4,6,8,8,6,8,12,12,8,10,16,16,10,12,20,20,12,16,26,26,16,24,34,34,24,0,0,0,0]
PK=[0,6,6,0,6,10,10,6,6,12,12,6,6,12,12,6,6,12,12,6,6,10,10,6,6,10,10,6,0,6,6,0]
PV={"b":[100+x for x in PM],"B":[275+x for x in PK],"w":[-100-PM[31-i]for i in range(32)],"W":[-275-PK[31-i]for i in range(32)]}
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p!=".":s+=PV[p][i];n+=1
 if n<=12:s+=s//6
 return s
def caps(b,i,path,out):
 p=b[i];up=p in"bB";king=p.isupper();any_=0
 for d in(range(4)if king else(2,3)if up else(0,1)):
  m,l=NB[i][d]
  if m<0 or l<0:continue
  q=b[m]
  if q=="."or(q in"bB")==up or b[l]!=".":continue
  any_=1;nb=b[:];nb[i]=".";nb[m]=".";nb[l]=p
  if not king and l//4==(7 if up else 0):nb[l]=p.upper();out.append((path+[l],nb))
  else:caps(nb,l,path+[l],out)
 if not any_ and len(path)>1:out.append((path,b))
def gen(b,side):
 up=side=="b";out=[]
 for i,p in enumerate(b):
  if p!="."and(p in"bB")==up:caps(b,i,[i],out)
 if out:return out
 for i,p in enumerate(b):
  if p=="."or(p in"bB")!=up:continue
  king=p.isupper()
  for d in(range(4)if king else(2,3)if up else(0,1)):
   m=NB[i][d][0]
   if m<0 or b[m]!=".":continue
   nb=b[:];nb[i]=".";nb[m]=p
   if not king and m//4==(7 if up else 0):nb[m]=p.upper()
   out.append(([i,m],nb))
 return out
def iscap(m):return abs(m[0][1]//4-m[0][0]//4)==2
N=[0];TT={};LIM=8500
class TO(Exception):pass
def key(b,m,side):
 nb=m[1];e="wW"if side=="b"else"bB"
 return sum(1 for x in nb if x in e)*-100-(50 if nb[m[0][-1]].isupper()and not b[m[0][0]].isupper()else 0)
def search(b,side,dep,a,be,ply):
 N[0]+=1
 if N[0]>LIM:raise TO()
 ms=gen(b,side)
 if not ms:return-100000+ply
 if dep<=0 and not iscap(ms[0]):return ev(b)if side=="b"else-ev(b)
 if dep<=0:dep=1
 k=("".join(b),side);e=TT.get(k);bm=None
 if e and e[0]>=dep:
  if e[2]==0:return e[1]
  if e[2]==2:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
  bm=e[3]
 ms.sort(key=lambda m:key(b,m,side))
 if bm:
  for j,m in enumerate(ms):
   if m[0]==bm:ms.insert(0,ms.pop(j));break
 v=-10**9;nx="w"if side=="b"else"b";a0=a;bp=None
 for path,nb in ms:
  s=-search(nb,nx,dep-1,-be,-a,ply+1)
  if s>v:v=s;bp=path
  if v>a:a=v
  if a>=be:break
 TT[k]=(dep,v,0 if a0<v<be else 2 if v>=be else 1,bp);return v
def choose(pos):
 f=pos.split();b=list(f[0]);side=f[1];ms=gen(b,side)
 if len(ms)==1:return"".join(SQ[i]for i in ms[0][0])
 ms.sort(key=lambda m:key(b,m,side));best=ms[0];nx="w"if side=="b"else"b"
 if len(TT)>300000:TT.clear()
 for dep in range(1,15):
  N[0]=0;cur=best;v=-10**9;a=-10**9
  try:
   for m in ms:
    s=-search(m[1],nx,dep-1,-10**9,-a,1)
    if s>v:v=s;cur=m
    if v>a:a=v
  except TO:break
  best=cur
 return"".join(SQ[i]for i in best[0])
#DRIVER
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"])})
