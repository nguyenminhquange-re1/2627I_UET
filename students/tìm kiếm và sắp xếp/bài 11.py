import ast
s=ast.literal_eval(input().strip())
a=[]
b=[]
for i in s:
  if i%2==0:
    a.append(i)
  else: b.append(i)
a.sort()
b.sort(reverse=True)
c=a+b

print(c)
