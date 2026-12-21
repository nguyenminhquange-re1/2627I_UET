def tong(x):
  sum=0
  for i in x:
    sum+=int(i)
  return sum
a=input().split()
b=[]
for i in a:
  sum=tong(i)
  b.append(sum)
print(b)