import math

L =float(input("Enter length of room:\n"))
B =float(input("Enter breadth of room:\n"))
n =float(input("Enter size of tiles:\n"))
c = float(input("Enter cost for one tile:\n"))

room_area = L*B
tile_area = n*n

num_tiles = math.ceil(room_area/tile_area)
total_price = num_tiles*c

print("total tiles required :\n",num_tiles)
print("total cost for fit the tiles:",total_price)
