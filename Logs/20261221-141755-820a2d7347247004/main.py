def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  s1=[None for i in range(256)]
  s2=[None for i in range(256)]
  for i in range(len(a)):
    k=ord(a[i])
    t=ord(b[i])
    if s1[k]==None:
      s1[k]=t
    if s2[t]==None:
      s2[t]==k
    if s1[k]!=None:
      if s1[k]!=t: return False
    if s2[t]!=None:
      if s2[t]!=k: return False
  return True
    
a, b = input().split()
print(is_isomorphic(a, b))