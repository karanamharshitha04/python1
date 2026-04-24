age=int(input("Enter the age:"))
hallticket=input("Enter have or not:")
if(age>=25) and (hallticket=="Have"):
    print("Allowed for exam")
else:
    print("Not allowed for exam")
#
amount=int(input("Enter the amount in the ATM:"))
limit=int(input("Enter the withdraw amount:"))
if(limit<=15000):
    print("valid")
else:
    print("Limit crossed")
print("Balance amount",amount-limit)    

