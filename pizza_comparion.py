r1 = int(input("enter radius first pizza:\n"))
p1 = int(input("enter price of first pizza:\n"))
r2 = int(input("enter radius second pizza:\n"))
p2 = int(input("enter price of second pizza:\n"))

area_1 = (22/7)*r1*r1
area_2 = (22/7)*r1*r1

value_1 = area_1/p1
value_2 = area_2/p2

if value_1 > value_2 :
    print("pizza_1 is better value")
elif value_1 < value_2 :
    print("pizza_1 is better value")
else:
    print("both pizzas have same value")
