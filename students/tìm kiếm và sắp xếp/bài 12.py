a=input()
k=int(input())
p=-1
for i in range(0,len(a)-k+1):
  p=max(p,int(a[i:i+k]))
print(p)
