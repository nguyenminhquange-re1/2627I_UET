from math import sqrt
class Triangle:
  def __init__(self,a,b,c):
    self.a=a
    self.b=b
    self.c=c
  def getarea(self):
    if self.a+self.b>self.c and self.a+self.c>self.b and self.b+self.c>self.a and a>0 and b>0 and c>0:
      p=(self.a+self.b+self.c)/2
      return sqrt(p*(p-self.a)*(p-self.b)*(p-self.c))
    else:
      return -1
a,b,c=map(int,input().split())
t=Triangle(a,b,c)
if t.getarea()==-1:
  print("invalid")
else:
  print(f"{t.getarea():.2f}")
