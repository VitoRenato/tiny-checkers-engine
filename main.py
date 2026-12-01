import json,os,urllib.request as u
S=[[-1]*4 for _ in range(32)]
J=[[] for _ in range(32)]
H=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 for d,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[i][d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[i].append((S[i][d],x*4+y//2,d))
 H.append('abcdefgh'[(i%4)*2+(i//4)%2]+str(i//4+1))
B=[1<<i for i in range(32)]
MB=[v-33 for v in b' )%)!!! "&&#%(($\'++(,//+0111!!! ']
MW=[MB[31-q] for q in range(32)]
KG=[v-40 for v in b'"(+%(.+%(.1+.41++14.+1.(%+.(%+("']
M=100000
N=[0];L=25000;T={};K=[0]*256;I=[0]*1024
def G(bm,wm,bk,wk,s):
 us,them=(bm|bk,wm|wk) if s==0 else (wm|wk,bm|bk)
 kg=bk|wk;oc=us|them;cm=0xF0000000 if s==0 else 15;md=(0,1) if s==0 else (2,3);cp=[]
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=(kg>>q)&1;ds=(0,1,2,3) if k else md;st=[(q,oc^l,them,0,(q,))]
  while st:
   c,o,t,t2,p=st.pop();aj=0
   for md_,ld,d in J[c]:
    if d not in ds or not(t>>md_)&1 or(o>>ld)&1:continue
    aj=1;t3=t2|B[md_]
    if not k and(cm>>ld)&1:cp.append((q,ld,t3,1,p+(ld,)))
    else:st.append((ld,o^B[md_],t^B[md_],t3,p+(ld,)))
   if not aj and t2:cp.append((q,c,t2,0,p))
 if cp:
  if len(cp)>1:
   z=set();r=[]
   for v in cp:
    k=(v[0],v[1],v[2])
    if k not in z:z.add(k);r.append(v)
   return r
  return cp
 o=[];m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=(kg>>q)&1;ds=(0,1,2,3) if k else md
  for d in ds:
   t=S[q][d]
   if t>=0 and not(oc>>t)&1:o.append((q,t,0,1 if not k and(cm>>t)&1 else 0,(q,t)))
 return o
def Y(bm,wm,bk,wk,s,mv):
 f,t,c,w=mv[:4]
 if s==0:
  a=(bk>>f)&1;bm=bm&~B[f]|B[t];wm&=~c;bk&=~c;wk&=~c
  if a:bk=bk^B[f]|B[t]
  elif w:bk|=B[t]
 else:
  a=(wk>>f)&1;wm=wm&~B[f]|B[t];bm&=~c;bk&=~c;wk&=~c
  if a:wk=wk^B[f]|B[t]
  elif w:wk|=B[t]
 return bm,wm,bk,wk
def E(bm,wm,bk,wk,s):
 a=0;p=0;m=bm
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if(bk>>q)&1:a+=280;p+=KG[q]
  else:a+=100;p+=MB[q]
 m=wm
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if(wk>>q)&1:a-=280;p-=KG[31-q]
  else:a-=100;p-=MW[q]
 n=(bm|wm|bk|wk).bit_count();v=a+p+a*(24-n)//96
 return v if s==0 else -v
def F(bm,wm,bk,wk,s,d,al,be,pl,q,gp):
 N[0]+=1
 if N[0]>=L:return 0
 if q>=40:return 0
 vs=G(bm,wm,bk,wk,s)
 if not vs:return -M+pl
 if gp>=400:return 0
 if d<=0 and not vs[0][2]:return E(bm,wm,bk,wk,s)
 if d<0:d=0
 k=(bm,wm,bk,wk,s,q);e=T.get(k);tm=None
 if e and e[0]>=d:
  v,fl,bv=e[1],e[2],e[3]
  if fl==0 or(fl==1 and v>=be)or(fl==2 and v<=al):return v
  tm=bv
 kw=bk|wk
 def ok(v):
  x=100000*(v==tm)
  if v[2]:x+=v[2].bit_count()*400+(v[2]&kw).bit_count()*300
  if v[3]:x+=200
  elif v==K[pl*2]:x+=150
  elif v==K[pl*2+1]:x+=100
  else:x+=min(I[v[0]*32+v[1]],90)
  return -x
 vs.sort(key=ok);bs=-M-1;bmv=vs[0];a0=al
 for v in vs:
  b2,w2,k2,j2=Y(bm,wm,bk,wk,s,v)
  x=-F(b2,w2,k2,j2,1-s,d-1,-be,-al,pl+1,0 if v[2] else q+1,gp+1)
  if N[0]>=L:return 0
  if x>bs:bs=x;bmv=v
  if x>al:al=x
  if al>=be:
   if not v[2]:K[pl*2+1]=K[pl*2];K[pl*2]=v;I[v[0]*32+v[1]]+=d*d
   break
 fl=1 if bs>=be else 2 if bs<=a0 else 0
 if abs(bs)<90000 and len(T)<300000:T[k]=(d,bs,fl,bmv)
 return bs
def R(bm,wm,bk,wk,s,q,gp):
 vs=G(bm,wm,bk,wk,s)
 if not vs:return None
 if len(vs)==1:return vs[0]
 N[0]=0;bv=vs[0]
 for d in range(2,11,2):
  al=-M-1;be=M+1;cb=None;cs=-M-1;od=[bv]+[v for v in vs if v!=bv]
  for v in od:
   b2,w2,k2,j2=Y(bm,wm,bk,wk,s,v)
   x=-F(b2,w2,k2,j2,1-s,d-1,-be,-al,1,0 if v[2] else q+1,gp+1)
   if N[0]>=L:break
   if x>cs:cs=x;cb=v
   if x>al:al=x
  if N[0]>=L:break
  if cb is not None:bv=cb
 return bv
def P(p,b):
 q=u.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();bm=wm=bk=wk=0
  for i,c in enumerate(z[0]):
   if c in 'bB':bm|=B[i]
   if c in 'wW':wm|=B[i]
   if c=='B':bk|=B[i]
   if c=='W':wk|=B[i]
  s=0 if z[1]=='b' else 1
  mv=R(bm,wm,bk,wk,s,int(z[2]),g["plies"])
  g=P("/move",{"game":g["game"],"move":"".join(H[q] for q in mv[4])})
