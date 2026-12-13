import ast
a=ast.literal_eval(input().strip())
q=ast.literal_eval(input().strip())
t=[None for i in range(len(q))]
for i in range(len(q)):
  for j in a:
    if q[i]>=j[0] and q[i]<=j[1]: 
      if t[i]==None: t[i]=j[1]-j[0]+1
      else: t[i]=min(t[i],j[1]-j[0]+1)
  if t[i]==None: t[i]=-1
print(t)
