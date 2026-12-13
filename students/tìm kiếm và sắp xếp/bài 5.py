def tr(a,x,l,r):
  t=-1
  while l<=r:
    mid=(l+r)//2
    if a[mid]==x:
      r=mid-1
      t=mid
    else:
      if a[mid]<x: l=mid+1
      else: r=mid-1
  return t
def ph(a,x,l,r):
  p=-1
  while l<=r:
    mid=(l+r)//2
    if a[mid]==x:
      l=mid+1
      p=mid
    else:
      if a[mid]<x: l=mid+1
      else: r=mid-1
  return p
def bs(a,x,i):
  l=i+1
  r=len(a)-1
  t=tr(a,x,l,r)
  p=ph(a,x,l,r)
  if t==-1: return 0
  else: return p-t+1
a=list(map(int,input().split()))
a.sort()
x=int(input())
sum=0
for i in range(len(a)-1):
  sum+=bs(a,x-a[i],i)
print(sum)
