transactions = [1000,2000,3000,7000]
amount = float(input("enter the amount"))

if amount > 1.3*max(transactions):
        print("alert transaction is higher than 30%")
        choice = input("enter yes to allow transaction or not to cance").lower()
        if choice == 'yes':
            transactions.append(amount)
            print("transaction successfull")
        else:
            print("transaction declined")
else:
        transactions.append(amount)
        print("transaction successfull")

