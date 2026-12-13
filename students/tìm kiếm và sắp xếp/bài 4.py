a=list(map(int,input().split()))
d={}
for i in a:
  if d.get(i)==None:
    d[i]=1
  else:
    d[i]+=1
value=-1
l=0
for k,v in d.items():
  if v>l:
    value=k
    l=v
print(f"{value} xuat hien nhieu nhat, som nhat, {l} lan")
