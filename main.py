import os
p='/input/';n,=os.listdir(p);a=[*open(p+n)][1:];w=open('/output/'+n[:-2]+'out','w')
while a:
 R,C=map(int,a.pop(0).split());W=-~C;g=[*'#'+''.join(a[:R])+'#'*W];a=a[R:];q,e=[g.index('S')],g.index('E');d=[0]*99999
 for x in q:
  for y in x-1,x+1,x-W,x+W:
   if g[y]>'#':g[y]='#';q+=y,;d[y]=-~d[x]
 print(d[e]or-1,file=w)