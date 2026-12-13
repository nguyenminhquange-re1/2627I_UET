a=input()
b=input()
k=len(b)
cnt=0
for i in range(len(a)-k+1):
  if a[i:i+k]==b: cnt+=1
print(cnt)
