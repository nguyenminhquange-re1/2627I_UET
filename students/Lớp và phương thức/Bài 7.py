class Student:
  def __init__(self,name):
    self.n=name
    self.l=[]
  def add_score(self,subject,score):
    self.l.append([subject,score])
  def avg(self):
    sum=0
    for i in self.l:
      sum+=i[1]
    return sum/len(self.l)
  def rank(self):
    if self.avg()>=8:
      return "Excellent"
    else:
      if self.avg()>=6.5 and self.avg()<8:
        return "Good"
      else:
        if self.avg()>=5 and self.avg()<6.5:
          return "Average"
        else:
          return "Poor"
  def best(self):
    b=0
    s=None
    for i in self.l:
      if i[1]>b:
        b=i[1]
        s=i[0]
    return s
name=input()
stu=Student(name)
n=int(input())
for i in range(n):
  sub,poi=input().split()
  stu.add_score(sub,float(poi))
print(f"{name} {stu.avg():.2f} {stu.rank()}")
print(f"{stu.best()}")
  
      
      
