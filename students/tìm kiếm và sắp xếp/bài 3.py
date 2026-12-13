def bubble_sort(a):
  for i in range(len(a)-1):
    for j in range(i+1,len(a)):
      if a[i]>a[j]: a[i],a[j]=a[j],a[i]
  return a
a=list(map(int,input().split()))
for i in bubble_sort(a): print(i,end=" ")
