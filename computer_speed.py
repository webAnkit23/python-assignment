speed = int(input("enter speed:\n"))
unit = input("enter unit (KHz, MHz, GHz):\n")

if unit == "KHz":
    cycles = speed * 10**3
elif unit == "MHz":
    cycles = speed * 10**6
elif unit == "GHz":
    cycles = speed * 10**9
else:
    print("invalid unit")
    cycles = None

if cycles is not None:
    print("no. of cycles per second:", cycles)

    
    

