print("************************Mobile Recharge System *****************************")
print("1.1day Recharge              - Rs 19 " )
print("2.28day Recharge             - Rs 320 ")
print("3.300day Recharge            - Rs 999")
print("4.1year Recharge             - Rs 3000")
choice = int(input("Select Recharge press(1-4)"))
match choice:
    case 1:
        Recharge = "1 day"
        
        price = 19
        
    case 2:
        Recharge = "28 day"
        
        price = 320
        
    case 3:
        Recharge = "300 day"
        
        price = 999
    case 4:
        Recharge = "1 YEAR"
        
        price = 3000
        
bill = price 
gst = (bill*18)/100
total = bill + gst
print(f"your recharge plan{Recharge}")
print(f"bill amount = {bill}")
print(f"gst = {gst}")
print(f"total pay = {total}")
    
    
    