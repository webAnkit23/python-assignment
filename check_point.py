x = int(input("enter the x-coordinate:\n"))
y = int(input("enter the y-coordinate:\n"))

if x > 0 and y > 0:
    print("point lies in 1st quadrant")
elif x < 0 and y > 0:
    print("point lies in 2nd quadrant")
elif x < 0 and y < 0:
    print("point lies in 3rd quadrant")
elif x > 0 and y < 0:
    print("point lies in 4th quadrant")

else:
    print("point lies on axis")
