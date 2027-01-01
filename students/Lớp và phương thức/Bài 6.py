class BankAccount:
  def __init__(self,owner,balance):
    self.o=owner
    self.b=balance
  def deposit(self,amount):
    self.b+=amount
    return self.b
  def withdraw(self,amount):
    if amount<=self.b:
      self.b-=amount
      return self.b
  def __str__(self):
    return f"{self.o}: {self.b :.2f}"
s,b=input().split()
bank=BankAccount(s,float(b))
n=int(input())
for i in range(n):
  cmd,x=input().split()
  if cmd=="DEPOSIT":
    bank.deposit(float(x))
  else:
    bank.withdraw(float(x))
print(bank)
    
