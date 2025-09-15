import math

a = int(input("enter value of a:\n"))
b = int(input("enter value of b:\n"))
c = int(input("enter value of c:\n"))

if a+b>c and b+c>a and c+a>b :
    s = (a+b+c)/2
    area = math.sqrt(s*(s-a)*(s-b)*(s-c))
    print("area of triangle:",area)
else:
    print("enter valid sides of triangle")
