class TimeStamp:
  def __init__(self,h,m,s):
    self.h=h
    self.m=m
    self.s=s
  def isValid(self):
    k=self.h
    q=self.m
    p=self.s
    if not ((k>=0 and k<=23) and (q>=0 and q<=59) and (p>=0 and p<=59)):
      return False
    return True
  def nextSecond(self):
    if self.h==23 and self.m==59 and self.s==59:
      return TimeStamp(00,00,00)
    else:
      if self.m==59 and self.s==59:
        return TimeStamp(self.h+1,0,0)
      else:
        if self.s==59:
          return TimeStamp(self.h,self.m+1,0)
        else:
          return TimeStamp(self.h,self.m,self.s+1)
  def previousSecond(self):
    if self.h==0 and self.m==0 and self.s==0:
      return TimeStamp(23,59,59)
    else:
      if self.m==0 and self.s==0:
        return TimeStamp(self.h-1,59,59)
      else:
        if self.s==0:
          return TimeStamp(self.h,self.m-1,59)
        else:
          return TimeStamp(self.h,self.m,self.s-1)
  def __str__(self):
    s1=str(self.h)
    s2=str(self.m)
    s3=str(self.s)
    if len(s1)==1:
      s1='0'+s1
    if len(s2)==1:
      s2='0'+s2
    if len(s3)==1:
      s3='0'+s3
    return f"{s1}:{s2}:{s3}"
h,m,s=input().split(':')
t=TimeStamp(int(h),int(m),int(s))
if t.isValid():
  print(t.nextSecond())
  print(t.previousSecond())
else:
  print("INVALID")
