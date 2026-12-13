import os
os.umask(0o022)
I=os.getenv('INPUT_DIR','/input');O=os.getenv('OUTPUT_DIR','/output')
f=os.listdir(I)[0];d=open(I+'/'+f).read().split();p=1;a=[]
while p<len(d):
 R,C=map(int,d[p:p+2]);p+=2;g=d[p:p+R];p+=R;W=C+1;j='#'*W+'#'.join(g)+'#'*W
 s=j.index('S');e=j.index('E');q=[s];v={s:0};n=-1
 for x in q:
  if x==e:n=v[x];break
  for t in x+1,x-1,x+W,x-W:
   if t not in v and j[t]>'#':v[t]=v[x]+1;q+=t,
 a+=str(n),
os.makedirs(O,0o755,exist_ok=True)
open(O+'/'+f[:-3]+'.out','w').write('\n'.join(a)+'\n')
