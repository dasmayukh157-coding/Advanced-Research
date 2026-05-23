print("AREA OF A TRIANGLE")
a=float(input("enter first number:"))
b=float(input("enter second number:"))
c=float(input("enter third number:"))
s=(a+b+c)/2
area =((s-a)*(s-b)*(s-c)*s)**0.5
print("area =",area)