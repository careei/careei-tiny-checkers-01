import json,os
from urllib.request import*
E=os.environ['MAKEFUN_ENV_URL']
S=[-1]*128;J=[-1]*128;NM=['']*32;MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q//4;f=(q&3)*2+(r&1);NM[q]=chr(97+f)+str(r+1);m=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 MP[q]=m;KP[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x<<2|y>>1
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x<<2|y>>1
CR=(15<<28,15);DD=((0,1),(2,3),(0,3))
B=W=K=SD=Q=GP=N=LIM=MV=0;BUD=2e4;TT={};KL=[0]*128;HI=[0]*2048;ST=[]
def jp(f,q,kg,o,t,tk,ph,mv):
 d0,d1=DD[2 if kg else SD];a=0
 for d in range(d0,d1+1):
  l=J[q*4+d];v=S[q*4+d]
  if l<0 or o>>l&1 or not t>>v&1:continue
  a=1;c=tk|1<<v
  if not kg and CR[SD]>>l&1:mv.append((f,l,c,ph+(l,)))
  else:jp(f,l,kg,o&~(1<<v),t&~(1<<v),c,ph+(l,),mv)
 if not a and tk and not any(x[:3]==(f,q,tk)for x in mv):mv.append((f,q,tk,ph))
def gen():
 u=(B,W)[SD];t=(W,B)[SD];o=B|W;mv=[];st=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=K>>q&1;jp(q,q,kg,o^l,t,0,(q,),mv)
  if not mv:
   d0,d1=DD[2 if kg else SD]
   for d in range(d0,d1+1):
    v=S[q*4+d]
    if v>=0 and not o>>v&1:st.append((q,v,0,(q,v)))
 return mv or st
def mk(mv):
 global B,W,K,SD,Q,GP
 ST.append((B,W,K,SD,Q,GP));f,t,c,_=mv;wk=K>>f&1;nk=wk or CR[SD]>>t&1
 if SD==0:B=B^1<<f|1<<t;W&=~c
 else:W=W^1<<f|1<<t;B&=~c
 K&=~c
 if wk:K^=1<<f|1<<t
 elif nk:K|=1<<t
 Q=0 if c else Q+1;SD^=1;GP+=1
def un():global B,W,K,SD,Q,GP;B,W,K,SD,Q,GP=ST.pop()
def ev():
 m=p=0;k=K
 for x,sg in((B,1),(W,-1)):
  while x:
   l=x&-x;q=l.bit_length()-1;x^=l;r=q if sg>0 else 31-q
   if k>>q&1:m+=sg*130;p+=sg*KP[r]
   else:m+=sg*100;p+=sg*MP[r]
 s=m+p+int(m*(24-(B|W).bit_count())/96)
 return s if SD==0 else -s
def ok(mv,tm,p,sd,k):
 f,t,c,_=mv
 if tm and(f,t,c)==tm:return 1<<30
 if c:return(1<<29)+c.bit_count()*4+(c&k).bit_count()
 if CR[sd]>>t&1 and not k>>f&1:return 1<<28
 kl=KL[p]
 if kl and(f,t,c)in kl:return(1<<27)+(kl[0]==(f,t,c))
 return min(HI[sd<<10|f<<5|t],2**27-1)
def sr(d,a,b,p):
 global N
 N+=1
 if LIM and N>=LIM:raise KeyError
 if Q>=40:return 0
 k0=K;sd=SD;key=(B,W,k0,sd,Q,min(400-GP,129));e=TT.get(key);tm=None
 if e and e[0]>=d:
  s=e[1];s=s-p if s>99e3 else s+p if s<-99e3 else s
  if e[2]==0 or e[2]==1 and s>=b or e[2]==2 and s<=a:return s
  tm=e[3]
 mv=gen()
 if not mv:return -100000+p
 if GP>=400:return 0
 if d<=0 and not mv[0][2]:return ev()
 mv.sort(key=lambda m:ok(m,tm,p,sd,k0),reverse=1)
 a0=a;best=-100001;bm=mv[0]
 for m in mv:
  mk(m);s=-sr(d-1,-b,-a,p+1);un()
  if s>best:best=s;bm=m
  if s>a:a=s
  if a>=b:
   if not m[2] and(k0>>m[0]&1 or not CR[sd]>>m[1]&1):
    kl=KL[p]
    if not kl or kl[0]!=m[:3]:KL[p]=[m[:3]]+(kl[:1] if kl else[])
    HI[sd<<10|m[0]<<5|m[1]]+=d*d+1
   break
 ss=best+p if best>99e3 else best-p if best<-99e3 else best
 TT[key]=(d,ss,2 if best<=a0 else 1 if best>=b else 0,bm[:3])
 return best
def rt():
 global N,LIM,MV,TT
 MV+=1;mv=gen()
 if len(mv)==1:return mv[0]
 if len(TT)>4e5:TT={}
 N=0;LIM=0;order=mv;best=order[0]
 for d in range(1,64):
  LIM=0 if d==1 else BUD if MV<999 else 12e3;sc=[]
  try:
   al=-100001
   for m in order:
    mk(m);s=-sr(d-1,-100001,-al,1);un();sc.append(s)
    if s>al:al=s
  except KeyError:break
  order=[m for s,m in sorted(zip(sc,order),key=lambda z:-z[0])];best=order[0]
  if max(sc)>=9e4:break
 return best
def setpos(p,gp):
 global B,W,K,SD,Q,GP
 s,sd,q=p.split();B=W=K=0
 for i,ch in enumerate(s):
  if ch!='.':
   v=1<<i
   if ch in'bB':B|=v
   else:W|=v
   if ch.isupper():K|=v
 SD=0 if sd=='b' else 1;Q=int(q);GP=gp
def post(p,b):
 try:return json.load(urlopen(Request(E+p,data=json.dumps(b).encode())))
 except Exception:return{'status':'error'}
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')!='your_move':break
  while g.get('status')=='your_move':
   setpos(g['position'],g.get('plies',0));mv=rt();ms=''.join(map(NM.__getitem__,mv[3]))
   if ms not in g['legal_moves']:ms=g['legal_moves'][0]
   g=post('/move',{'game':g['game'],'move':ms})
main()
