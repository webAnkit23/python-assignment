import re

password = input("Enter a password ")


if len(password) < 6:
    print("weak password")

elif ( re.search(r"[a-z]", password) and re.search(r"[A-Z]", password)
    and re.search(r"\d", password)
    and re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)
):
    print("Strong password ")
elif   re.search(r"[a-z]", password)  and re.search(r"[A-Z]", password) and re.search(r"\d", password):
    print("Medium password")
else:
    print("Weak password")