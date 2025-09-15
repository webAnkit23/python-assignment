color = input("input the color of the cylinder ").upper()
contents =  ""
if color == "O":
      contents = "Ammonia"
elif color == "Y" :
      contents = "Hydrogen"
elif color == "B":
      contents = "Carbon monoxide"
elif color == "G":
      contents = "Oxygen"
else :
      contents = "Contents Unknown"


print(contents)
