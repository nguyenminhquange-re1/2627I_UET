def gcd(a,b):
  while b!=0:
    a,b=b,a%b
  return a
def lcm(a,b):
  return (a*b)//gcd(a,b)
class Fraction:
  def __init__(self,num,den):
    self.n=num
    self.d=den
    if self.d<0:
      self.n=-self.n
      self.d=-self.d
    k=gcd(self.n,self.d)
    self.n=self.n//k
    self.d=self.d//k
  def __str__(self):
    return f"{self.n}/{self.d}"
  def add(self,other):
    b=lcm(self.d,other.d)
    tu=(self.n*(b//self.d))+(other.n*(b//other.d))
    k=gcd(tu,b)
    tu=tu//k
    b=b//k
    return Fraction(tu,b)
  def sub(self,other):
    b=lcm(self.d,other.d)
    tu=(self.n*(b//self.d))-(other.n*(b//other.d))
    k=gcd(tu,b)
    tu=tu//k
    b=b//k
    return Fraction(tu,b)
  def mul(self,other):
    tu=self.n*other.n
    m=self.d*other.d
    k=gcd(tu,m)
    tu=tu//k
    m=m//k
    return Fraction(tu,m)
  def div(self,other):
    tu=self.n*other.d
    m=self.d*other.n
    k=gcd(tu,m)
    tu=tu//k
    m=m//k
    return Fraction(tu,m)
a,b,op,c,d=input().split()
f1=Fraction(int(a),int(b))
f2=Fraction(int(c),int(d))
if op=='+':
  print(f1.add(f2))
else:
  if op=='-':
    print(f1.sub(f2))
  else:
      if op=='*':
        print(f1.mul(f2))
      else:
        print(f1.div(f2))
