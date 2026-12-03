import json,os,urllib.request as u
o=os.environ["MAKEFUN_ENV_URL"];n=15000
f=[i//4 for i in range(32)];Y=[(i%4)*2+(i//4)%2 for i in range(32)]
d=[-1]*128;e=[-1]*128
for s in range(32):
 for r in(1,-1):
  for w in(-1,1):
   q=(r<0)*2+(w>0)
   r1,w1=f[s]+r,Y[s]+w
   if 0<=r1<8 and 0<=w1<8:d[s*4+q]=r1*4+(w1-(r1%2))//2
   r2,w2=f[s]+2*r,Y[s]+2*w
   if 0<=r2<8 and 0<=w2<8:e[s*4+q]=r2*4+(w2-(r2%2))//2
a=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1);B=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6);c=(0xF0000000,15);h=100000
i={};j=[0]*2048;K=[0];l=[0];m=[0]
def E(b,w,k,s):
 t=p=0;z=b
 while z:
  q=z.bit_length()-1;z^=1<<q
  if k>>q&1:t+=130;p+=B[q]
  else:t+=100;p+=a[q]
 z=w
 while z:
  q=z.bit_length()-1;z^=1<<q
  if k>>q&1:t-=130;p-=B[31-q]
  else:t-=100;p-=a[31-q]
 v=t+p+int(t*(24-(b|w).bit_count())/96)
 return v if s==0 else -v
def J(a,s,y,q,r,t,x,u,v,w):
 o2=False
 for q2 in range(q,r+1):
  w2=e[s*4+q2]
  if w2<0 or t>>w2&1:continue
  y2=d[s*4+q2]
  if not v>>y2&1:continue
  o2=True;t2=x|1<<y2
  if not y and (w>>w2)&1:u.append((a,w2,t2))
  else:J(a,w2,y,q,r,t&~(1<<y2),t2,u,v&~(1<<y2),w)
 if not o2 and x:u.append((a,s,x))
def G(b,w,k,s):
 u=b if s==0 else w;v=w if s==0 else b;t=b|w;mv=[];st=[]
 z=u
 while z:
  q=z.bit_length()-1;z^=1<<q;y=(k>>q)&1
  q2,r=(0,3) if y else (0,1) if s==0 else (2,3)
  for q3 in range(q2,r+1):
   y2=d[q*4+q3];w2=e[q*4+q3]
   if w2>=0 and not t>>w2&1 and v>>y2&1:
    t2=1<<y2
    if not y and (c[s]>>w2)&1:mv.append((q,w2,t2))
    else:J(q,w2,y,q2,r,t&~(1<<q)&~t2,t2,mv,v&~t2,c[s])
   elif y2>=0 and not t>>y2&1:st.append((q,y2,0))
 return mv if mv else st
def D(b,w,k,s,q,t,v):
 y=(k>>q)&1;z=y or (c[s]>>t)&1
 if s==0:b=(b^(1<<q))|(1<<t);w&=~v
 else:w=(w^(1<<q))|(1<<t);b&=~v
 k&=~v
 if y:k^=(1<<q)|(1<<t)
 elif z:k|=1<<t
 return b,w,k
def N(b,w,k,s,dep,al,be,ply,qt,gp):
 K[0]+=1
 if l[0] and K[0]>=l[0]:m[0]=1;return 0
 if qt>=40 or gp>=400:return 0
 key=b|w<<32|k<<64|s<<96|qt<<97
 z=i.get(key);tm=None
 if z:
  q,r,fl,tm=z
  if r>=dep:
   sc=q-ply if q>99000 else q+ply if q<-99000 else q
   if fl==0 or fl==1 and sc>=be or fl==2 and sc<=al:return sc
 mv=G(b,w,k,s)
 if not mv:return -h+ply
 cp=mv[0][2]!=0
 if dep<=0 and not cp:return E(b,w,k,s)
 def ky(x):
  q,t,v=x
  if x==tm:return(3,0)
  if v:return(2,(v&k).bit_count()*2+v.bit_count())
  if not (k>>q)&1 and (c[s]>>t)&1:return(1,0)
  return(0,j[s*1024+q*32+t])
 mv.sort(key=ky,reverse=True);al0=al;bt=-h-1;bm=mv[0]
 for q,t,v in mv:
  b2,w2,k2=D(b,w,k,s,q,t,v)
  sc=-N(b2,w2,k2,s^1,dep-1,-be,-al,ply+1,0 if v else qt+1,gp+1)
  if m[0]:return 0
  if sc>bt:bt=sc;bm=(q,t,v)
  if sc>al:al=sc
  if al>=be:
   if not v:j[s*1024+q*32+t]+=dep*dep+1
   break
 st=bt+ply if bt>99000 else bt-ply if bt<-99000 else bt
 fl=2 if bt<=al0 else 1 if bt>=be else 0
 i[key]=(st,dep,fl,bm);return bt
def R(b,w,k,s,qt,gp,lg):
 mv=[M(x) for x in lg];bt=mv[0];K[0]=0
 for dep in range(1,64):
  l[0]=0 if dep==1 else n;m[0]=0;sc=[];al=-h-1
  for x in mv:
   q,t,v=x;b2,w2,k2=D(b,w,k,s,q,t,v)
   z=-N(b2,w2,k2,s^1,dep-1,-h-1,-al,1,0 if v else qt+1,gp+1)
   if m[0]:break
   sc.append((z,x))
   if z>al:al=z
  if m[0]:break
  sc.sort(key=lambda x:-x[0]);bt=sc[0][1];mv=[x for _,x in sc]
  if sc[0][0]>99000:break
 return bt
def P(p,bb):
 r=u.Request(o+p,data=json.dumps(bb).encode())
 with u.urlopen(r) as x:return json.load(x)
def Q(q):
 y=ord(q[0])-97;r=int(q[1])-1
 return r*4+(y-(r%2))//2
def M(s):
 q=[Q(s[i:i+2]) for i in range(0,len(s),2)];v=0
 for a,b in zip(q,q[1:]):
  if abs(f[a]-f[b])==2:
   r2=(f[a]+f[b])//2;w2=(Y[a]+Y[b])//2;v|=1<<(r2*4+(w2-(r2%2))//2)
 return q[0],q[-1],v
def A(p):
 s=p.split();b=w=k=0
 for z,ch in enumerate(s[0]):
  if ch in'bB':b|=1<<z
  elif ch in'wW':w|=1<<z
  if ch.isupper():k|=1<<z
 return b,w,k,0 if s[1]=='b' else 1,int(s[2])
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,qt=A(g["position"]);lg=g["legal_moves"]
  q,t,v=R(b,w,k,s,qt,g["plies"],lg)
  mv=next((x for x in lg if M(x)==(q,t,v)),lg[0])
  g=P("/move",{"game":g["game"],"move":mv})
