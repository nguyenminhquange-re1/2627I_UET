# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
from math import sqrt
def snt(x):
  for i in range(2,int(sqrt(x)+1)):
    if x%i==0: return False
  return x>1
n=int(input())
while n<=0:
  n=int(input())
print(snt(n))
  