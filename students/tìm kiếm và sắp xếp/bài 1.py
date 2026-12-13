def binary_search(a,t):
  if len(a)==0: return -1
  l=0
  r=len(a)-1
  while l<=r:
    mid=(l+r)//2
    if a[mid]==t: return mid+1
    else:
      if a[mid]<t: l=mid+1
      else: r=mid-1
  return -1
a=list(map(int,input().split()))
t=int(input())
print(binary_search(a,t))
