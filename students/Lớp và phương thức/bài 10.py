from math import sqrt
class ComplexNumber:
  def __init__(self,real,imagi):
    self.r=real
    self.i=imagi
  def __add__(self,other):
    return ComplexNumber(self.r+other.r,self.i+other.i)
  def __mul__(self,other):
    return ComplexNumber(self.r*other.r-self.i*other.i,self.r*other.i+self.i*other.r)
  def __abs__(self):
    k=self.r**2+self.i**2
    return sqrt(k)
  def __str__(self):
    if self.i<0:
      return f"{self.r:.2f}{self.i:.2f}i"
    else:
      return f"{self.r:.2f}+{self.i:.2f}i"
  def conjugate(self):
    return ComplexNumber(self.r,-self.i)
a1,b1=map(float,input().split())
c1=ComplexNumber(a1,b1)
a2,b2=map(float,input().split())
c2=ComplexNumber(a2,b2)
print(c1.__add__(c2))
print(c1.__mul__(c2))
c3=c1.__mul__(c2)
print(f"{c3.__abs__():.2f}")
print(c3.conjugate())
    
    
