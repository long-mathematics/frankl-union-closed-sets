from base import logs,LOG
from math import log
from functools import cache
def capupper(m,N,c):
 # Necessary cumulative bound in an inclusion-compatible order, first row empty.
 stack=[(1,c*c)]
 for i in range(2,m+1):
  f=min(N,c+i-1)**2
  while len(stack)>=2:
   j,x=stack[-1];h,z=stack[-2]
   if (f-x)*(j-h)>(x-z)*(i-j):break
   stack.pop()
  stack.append((i,f))
 # fixed empty output, sorted convex slopes on remaining coords
 s=c*c*logs(c*c)[0] if c else 0
 for (i,x),(j,y) in zip(stack,stack[1:]):
  if y>x:s+=(y-x)*logs(y-x,j-i)[0]
 return 2*N*N*logs(N)[1]-s
def scalar(n,m,D,e,c=2,verbose=False):
 L=m-n-2;k=D-n;q=L-k;N=L+c
 if k<e:return True
 # only coarse entropy; optional degree correction unnecessary.
 low=(16180339*(q+c)*(N*logs(N)[0]-c*logs(c)[1]))//10**7
 up=capupper(m,N,c)
 if low>up:return True
 from entropy.general_matched_entropy import general_correction
 correction=general_correction(n,L,k,e,price=0)
 if verbose:print(n,round((up-low)/LOG),correction)
 return low+correction*LOG>up
if __name__=='__main__':
 for n in range(15,45):
  try: print(n,scalar(n,153,75,4,verbose=True))
  except AssertionError:print(n,'EMPTY')
