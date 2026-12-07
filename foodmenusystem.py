print("***********************Food Menu System*************************")
print("1.pizza               -Rs.200")
print("2.Burger               -Rs.100")
print("3.Sandwich              -Rs.150")
print("4.pasta                 -Rs.120")
print("5.coffe                 -Rs.50")
choice = int(input("select dish 1 to 5"))
match choice:
    case 1:
        dish = "pizza"
        qnty = int(input("enter the qnty"))
        price = 200
    case 2:
        dish = "Burger"
        qnty = int(input("enter the qnty"))
        price = 100
    case 3:
        dish = "sandwich"
        qnty = int(input("enter the qnty"))
        price = 150
    case 4:
        dish = "Pasta"
        qnty = int(input("enter the qnty"))
        price = "50"
        
        
        
bill = price * qnty
gst = (bill*18)/100
total = bill + gst

print(f"you order a {dish} and qnty={qnty}")
print(f"bill amount={bill}")
print(f"gst={gst}")
print(f"total pay={total}")
    