n=int(input())
a=list(map(int,input().split()))
b=[]
for i in range(len(a)):
  if a[i]==7: b.append(i)
if len(b)==0: print("Not found")
else:
  b.sort(reverse=True)
  for i in b:
    print(i,end=" ")
