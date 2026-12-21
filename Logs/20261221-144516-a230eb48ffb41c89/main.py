def check(n,k):
  if n==0 and k!=0: return False
  for i in range(k+1):
    v=2*i
    if v==n: return True
    for j in range(k-i+1):
      v+=(-1)*j
      if v==n: return True
  return False
      
n,k=map(int,input().split())
if check(n,k): print("YES")
else: print("NO")