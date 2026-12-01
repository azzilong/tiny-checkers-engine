import json,os,urllib.request as u
V=200;N=20000;U=1100000;M=100000
R=(1,1,-1,-1);F=(-1,1,-1,1);S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d in range(4):
  x=r+R[d];y=f+F[d];a=x+R[d];b=y+F[d]
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
  if 0<=a<8 and 0<=b<8:J[q*4+d]=a*4+b//2
D={1<<i:i for i in range(32)};P=[x-48 for x in b"/848000/155247736::7;>>:?@@@000/"];Q=[x-48 for x in b"*03-063-06936<9339<63960-360-30*"]
Y=(0xF0000000,15);T={};L=[[0,0] for _ in range(128)];H=[0]*2048;C=[0]*4
def j(a,b,k,d,o,t,u,v,w):
 e=0
 for x in d:
  l=J[b*4+x]
  if l<0 or o>>l&1:continue
  n=S[b*4+x]
  if not t>>n&1:continue
  e=1;z=u|1<<n
  if not k and w>>l&1:
   h=a|l<<5|z<<10|1<<42
   if h not in v:v.append(h)
  else:j(a,l,k,d,o&~(1<<n),t&~(1<<n),z,v,w)
 if not e and u:
  h=a|b<<5|u<<10
  if h not in v:v.append(h)
def G(B,W,K,s):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;y=Y[s];e=(0,1) if s==0 else(2,3);v=[];w=[]
 m=u
 while m:
  l=m&-m;q=D[l];m^=l;k=K>>q&1;d=(0,1,2,3) if k else e
  for x in d:
   z=S[q*4+x]
   if z>=0 and not o>>z&1:w.append(q|z<<5|(not k and y>>z&1)<<42)
   z=J[q*4+x]
   if z<0 or o>>z&1:continue
   n=S[q*4+x]
   if not t>>n&1:continue
   g=1<<n
   if not k and y>>z&1:v.append(q|z<<5|g<<10|1<<42)
   else:j(q,z,k,d,o&~(1<<q)&~g,t&~g,g,v,y)
 return v or w
def Z(B,W,K,s,m,q):
 a=m&31;b=m>>5&31;e=m>>10&0xFFFFFFFF;h=m>>42;g=K>>a&1
 B,W=(B&~(1<<a)|1<<b,W&~e) if s==0 else(B&~e,W&~(1<<a)|1<<b)
 K&=~e&~(1<<a)
 if g or h:K|=1<<b
 return B,W,K,1-s,0 if e else q+1
def E(B,W,K):
 a=b=0
 for m,s in((B,1),(W,-1)):
  while m:
   l=m&-m;q=D[l];m^=l;z=q if s>0 else 31-q
   if K>>q&1:a+=s*V;b+=s*Q[z]
   else:a+=s*100;b+=s*P[z]
 n=(B|W).bit_count()
 return a+b+a*(24-n)//96
def o(m,t,K,y,s):
 e=m>>10&0xFFFFFFFF
 return 1<<40 if m==t else(e.bit_count()*100+(e&K).bit_count()*100+(m>>42&1)*30)<<20 if e else 50<<20 if m>>42&1 else 40<<20 if m==L[y][0] else 30<<20 if m==L[y][1] else H[s*1024+(m&1023)]
def X(B,W,K,s,q,y,d,a,b,g):
 C[0]+=1
 if C[0]>=C[1]:C[2]=1;return 0
 if q>=40:return 0
 v=G(B,W,K,s)
 if not v:return-M+y
 if g>=400:return 0
 e=v[0]>>10!=0
 if y>=120 or d<=0 and not e:
  z=E(B,W,K);return z if s==0 else-z
 if d<0:d=0
 k=B|W<<32|K<<64|s<<96|q<<97|g<<104;t=T.get(k);r=-1
 if t:r=t[3]
 if t and t[1]>=d:
  z=t[0]
  if t[2]==1 or t[2]==2 and z>=b or t[2]==3 and z<=a:return z
 if len(v)>1:v.sort(key=lambda m:o(m,r,K,y,s),reverse=True)
 A=a;f=-M-1;h=v[0]
 for m in v:
  B2,W2,K2,s2,q2=Z(B,W,K,s,m,q);z=-X(B2,W2,K2,s2,q2,y+1,d-1,-b,-a,g+1)
  if C[2]:return 0
  if z>f:f=z;h=m
  if z>a:a=z
  if a>=b:
   if not(m>>10&0xFFFFFFFF) and not m>>42:
    if L[y][0]!=m:L[y][1]=L[y][0];L[y][0]=m
    i=s*1024+(m&1023);z=H[i]+d*d+1;H[i]=z if z<1<<20 else(1<<20)-1
   break
 T[k]=(f,d,1 if f>A and f<b else 2 if f>=b else 3,h)
 return f
def R(B,W,K,s,q,g,l):
 if len(T)>300000:T.clear()
 v=[]
 for z in l:
  c=[(int(z[i+1])-1)*4+(ord(z[i])-97)//2 for i in range(0,len(z),2)]
  e=0
  for x,y in zip(c,c[1:]):
   if abs(x//4-y//4)==2:e|=1<<((x//4+y//4)//2*4+(x%4*2+x//4%2+y%4*2+y//4%2)//4)
  w=Y[s]>>c[-1]&1 and not K>>c[0]&1
  v.append((c[0]|c[-1]<<5|e<<10|w<<42,z))
 if len(v)==1:return v[0][1]
 r=U-C[3];n=N if r>=10*N else max(1500,r//10);o=v;f=v[0];C[0]=0
 for d in range(1,19):
  C[1]=1<<30 if d==1 else n;C[2]=0;a=-M-1;w=[]
  for m,z in o:
   B2,W2,K2,s2,q2=Z(B,W,K,s,m,q);x=-X(B2,W2,K2,s2,q2,1,d-1,-M-1,-a,g+1);w.append((x,m,z))
   if C[2]:break
   if x>a:a=x
  if C[2]:break
  w.sort(key=lambda t:-t[0]);o=[(m,z) for _,m,z in w];f=o[0]
  if w[0][0]>=M-200:break
 C[3]+=C[0]
 return f[1]
E2=os.environ["MAKEFUN_ENV_URL"]
def P4(a,b):
 r=u.Request(E2+a,data=json.dumps(b).encode())
 with u.urlopen(r,timeout=9) as x:return json.load(x)
def main():
 cur=-1
 while True:
  g=P4("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   if g["game"]!=cur:cur=g["game"];C[3]=0
   t,s,q=g["position"].split();B=W=K=0
   for i,ch in enumerate(t):B|=(ch in 'bB')<<i;W|=(ch in 'wW')<<i;K|=(ch in 'BW')<<i
   g=P4("/move",{"game":g["game"],"move":R(B,W,K,0 if s=="b" else 1,int(q),g["plies"],g["legal_moves"])})
main()
