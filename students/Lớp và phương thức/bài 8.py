from math import sqrt
from math import acos
from math import pi
class Coordinates:
  def __init__(self,x,y,z):
    self.x=x
    self.y=y
    self.z=z
  def canh(self,other):
    return Coordinates(other.x-self.x,other.y-self.y,other.z-self.z)
  def length(self):
    k=self.x**2+self.y**2+self.z**2
    return sqrt(k)
  def tich_co_huong(self,other):
    h=self.y*other.z-self.z*other.y
    t=self.z*other.x-self.x*other.z
    c=self.x*other.y-self.y*other.x
    return Coordinates(h,t,c)
  def tich_vo_huong(self,other):
    return self.x*other.x+self.y*other.y+self.z*other.z
A=Coordinates(*map(float,input().split()))
B=Coordinates(*map(float,input().split()))
C=Coordinates(*map(float,input().split()))
D=Coordinates(*map(float,input().split()))
AB=A.canh(B)
AC=A.canh(C)
BC=B.canh(C)
BD=B.canh(D)
mp1=AB.tich_co_huong(AC)
mp2=BC.tich_co_huong(BD)
tu=mp1.tich_vo_huong(mp2)
m=mp1.length()*mp2.length()
goc=acos(abs(tu/m))
goc=goc*180/pi
print(f"{goc:.2f}")



