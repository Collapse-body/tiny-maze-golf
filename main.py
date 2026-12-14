import os
f,=os.listdir('/input')
l=open('/input/'+f).read().split()[1:]
o=[]
while l:
 R,C=map(int,l[:2]);W=C+1
 g='#'*W+'#'.join(l[2:2+R])+'#'*W;del l[:2+R]
 e=g.find('E');d={g.find('S'):0};q=[*d]
 for p in q:
  for n in p+1,p-1,p+W,p-W:
   if g[n]>'#'and n not in d:d[n]=d[p]+1;q+=[n]
 o+=[str(d.get(e,-1))]
open('/output/'+f[:-2]+'out','w').write('\n'.join(o)+'\n')