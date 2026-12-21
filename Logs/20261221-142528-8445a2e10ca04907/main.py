def tong(x):
  sum=0
  for i in x:
    sum+=int(i)
  return sum
a=input().split()
b=[]
for i in range(len(a)):
  sum=tong(a[i])
  b.append(sum)
  a[i]=int(a[i])
print(a)
nho=[]
bang=[]
