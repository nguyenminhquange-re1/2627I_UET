class Robot:
  def __init__(self,name,hp,atk):
    self.n=name
    self.h=hp
    self.a=atk
  def is_alive(self):
    return self.h>0
  def receive_damage(self,amount):
    if amount>=self.h: self.h=0
    else: self.h-=amount
  def attack(self,other):
    other.receive_damage(self.a)
class Tanker(Robot):
  def __init__(self,name,hp,atk,defense):
    super().__init__(name,hp,atk)
    self.d=defense
    self.s=0
  def attack(self,other):
    super().attack(other)
    self.s+=1
  def receive_damage(self,amount):
    super().receive_damage(max(amount-self.d-self.s,0))
    self.s=0
class Assassin(Robot):
  def __init__(self,name,hp,atk):
    super().__init__(name,hp,atk)
    self.hs=hp
    self.c=0
    self.s=False
  def attack(self,other):
    self.c+=1
    if self.c==3:
      self.a*=2
      super().attack(other)
      self.a/=2
      self.c=0
    else:
      super().attack(other)
  def receive_damage(self,amount):
    if self.s==False:
      super().receive_damage(amount)
    else:
      super().receive_damage(int(amount/2))
    if self.h<=self.hs*0.3:
      self.s=True
tanker=input().split()
t=Tanker(tanker[1],int(tanker[2]),int(tanker[3]),int(tanker[4]))
assa=input().split()
ass=Assassin(assa[1],int(assa[2]),int(assa[3]))
n=int(input())
for i in range(n):
  ro=input()
  if ro==t.n:
    if t.is_alive() and ass.is_alive():
      t.attack(ass)
  else:
    if t.is_alive() and ass.is_alive():
      ass.attack(t)
print(f"{t.n}: HP={t.h}")
print(f"{ass.n}: HP={ass.h}")
  
    
    
    
