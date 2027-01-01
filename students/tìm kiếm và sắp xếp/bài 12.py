a=input()
b=[]
for i in a:
  b.append(i)
k=int(input())
d=len(a)-k
for i in range(d):
  check=0
  for i in range(len(b)-1):
    if b[i]<b[i+1]:
      check=1
      b.pop(i)
      break
  if check==0:
    b.pop()
for i in b:
  print(i,end="")
