withdraw_amount = int(input("enter the total balances"))
account_balances = int(input("enter the withdraw balances"))
if withdraw_amount <= account_balances:
    print("withdraw successfull")
else:
     print("withdraw unsucessfull")
