def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  s1=[None for i in range(256)]
  s2=[None for i in range(256)]
  for i in range(len(a)):
    k=ord(a[i])
    t=ord(b[i])
    if s1[k]==None and s2[t]==None:
      s1[k]=t
      s2[t]=k
    else:
      
a, b = input().split()
print(is_isomorphic(a, b))