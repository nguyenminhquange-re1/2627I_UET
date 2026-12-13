n=int(input())
a=[]
index=None
for i in range(n):
  s=input()
  a.append(s)
  if s=="Nemo": index=i
if index==0: 
  print(f"{a[-1]} and {a[1]}")
else:
  if index==len(a)-1:
    print(f"{a[index-1]}and {a[0]}")
  else:
    print(f"{a[index-1]} and {a[index+1]}")
