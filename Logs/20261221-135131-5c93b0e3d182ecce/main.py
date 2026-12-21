from math import sqrt
a=float(input())
b=float(input())
c=float(input())
if a==0:
  if b==0:
    if c==0:
      print("Vo so nghiem")
    else:
      print("Vo nghiem")
  else:
    print(f"Nghiem x = {-c/b:.2f}")
else:
  d=(b**2)-4*a*c
  if d<0:
    print("Vo nghiem")
  else:
    if d==0:
      print(f"Nghiem kep x = {-b/(2*a):.2f}")
    else:
      x1=(-b-sqrt(d))/(2*a)
      x2=(-b+sqrt(d))/(2*a)
      print(f"Nghiem x1 = {min(x1,x2):.2f}, x2 = {max(x1,x2):.2f}")