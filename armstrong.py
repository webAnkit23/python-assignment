num = input("enter the number ")
temp = num
sum = 0
while num > 0:
    d = num % 10
    sum += d * d *d
    num =num//10

if temp == sum:
    print("yes it is an armstrong number")
else:
    print("it is NOT an arnstrong number")
