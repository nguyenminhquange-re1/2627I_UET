def tong(x):
  sum=0
  for i in x:
    sum+=int(i)
  return sum
a=input().split()
d={}
for i in a:
  d[int(i)]=tong(i)
b=dict(sorted(d.values))
print(b)

    
