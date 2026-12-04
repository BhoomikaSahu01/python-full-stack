'''Clothing Billing system'''
print("**************Clothing Billing System*****************")
print("1.Jeans                  -Rs1000")
print("2.Shirts                 -Rs500")
print("3.Tops                   -Rs6000")
print("4.skirts                 -Rs 300")
print("5.Denim Jacket           -Rs800")
choice = int(input("select clothes press(1-5)"))
match choice:
    case 1:
        clothes = "Jeans"
        qnty = int(input("Enter the qnty"))
        price = 1000
    case 2:
        clothes = "Shirts"
        qnty = int(input("enter the qnty"))
        price = 500
    case 3:
        clothes = "Tops"
        qnty = int(input("enter the qnty"))
        price = 6000
    case 4:
        clothes = "Skirts"
        qnty = int(input("enter the qnty"))
        price = 300
    case 5:
        clothes = "Denim Jacket"
        qnty = int(input("enter the qnty"))
        price = 800
bill = price * qnty
gst = (bill * 18)/100
total = bill + gst
print(f" Yout Clothes {clothes} and qnty={qnty}")
print(f"bill amount = {bill}")
print(f"gst = {gst}")
print(f"tatal pay = {total}")