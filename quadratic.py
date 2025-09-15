a = input("enter coeffecient of x^2 ")
b= input("enter coeffecient of x^1 ")
c =input("enter coeffecient of x^0 ")

discriminant = b*b - 4 * a * c

if(discriminant < 0):
    print("complex roots")

else:
    print("reals roots are")
    print((-b + discriminant**0.5)/2*a)
    print((-b - discriminant**0.5)/2*a)