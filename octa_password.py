blood = input("enter blood group ")
month = input("enter month of birth ")
date = input("enter date of birth ")
mobile =  input("enter mobile number ")

print (blood[0].upper() + month[0:3].lower() + ("0" + date if len(date) == 1 else date)  + mobile[-3:])