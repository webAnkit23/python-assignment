size = int(input("enter size :\n"))
unit = input("enter unit(B/KB/MB/GB):\n")

if unit=="B" :
    bytes_size = size
elif unit =="KB" :
    bytes_size = size*1024
elif unit =="MB" :
    bytes_size = size*1024**2
elif unit =="GB" :
    bytes_size = size*1024**3
else :
    print("invaild unit")
    bytes_size = None

if bytes_size is not None:
    print("address bus size:",bytes_size)
