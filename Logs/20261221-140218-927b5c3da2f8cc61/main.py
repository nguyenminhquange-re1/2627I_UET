from math import sqrt
def classifyNumber(n):
  if n==1: return -1
    # add your code here
  sum=1
  for i in range(2,int(sqrt(n)+1)):
    if n%i==0:
      if i!=int(n/i):
        sum+=(i+int(n/i))
      else: sum+=i
  if sum==n: return 0
  if sum<n: return -1
  return 1

n = int(input())
print(classifyNumber(n))