def tang(a):
  if len(a)==0: return 0
  if len(a)==1: return 1
  d=[1 for i in range(len(a))]
  for i in range(1,len(a)):
    for j in range(i):
      if a[i]>a[j]: 
        d[i]=max(d[i],d[j]+1)
  return max(d)
import ast
a=ast.literal_eval(input().strip())
print(tang(a))
