a = int(input("enter the total order"))
b = int(input("enter= a delivery charges"))
c = a+b
print(c)
if a >= 500:
    print("free delivery")
    d= c-b
    print(d)
else:
    print("applys delivery charges")
    print(c)    
