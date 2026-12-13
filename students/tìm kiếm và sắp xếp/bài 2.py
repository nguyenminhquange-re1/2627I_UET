def tr(arr,x):
  l=0
  r=len(arr)-1
  i=-1
  while l<=r:
    mid=(l+r)//2
    if arr[mid]==x:
      i=mid
      r=mid-1
    else:
      if arr[mid]<x: l=mid+1
      else: r=mid-1
  return i
def ph(arr,x):
  l=0
  r=len(arr)-1
  i=-1
  while l<=r:
    mid=(l+r)//2
    if arr[mid]==x:
      i=mid
      l=mid+1
    else:
      if arr[mid]<x: l=mid+1
      else: r=mid-1
  return i
def count_occurrences(arr,x):
  if tr(arr,x)==-1: return 0
  else: return ph(arr,x)-tr(arr,x)+1
arr=list(map(int,input().split()))
arr.sort()
x=int(input())
print(count_occurrences(arr,x))
