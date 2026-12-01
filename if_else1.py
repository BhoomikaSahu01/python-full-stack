# if else condition
# profit or loss
# sp = int(input("enter selling price:"))
# cp = int(input("enter cost price"))

# if sp > cp:
#     print("profit", sp - cp)
# elif cp > sp:
#     print("loss", cp - sp)
# else:
#     print("no profit")

# sum of three numbers in triangle
# a = int(input("enter a number:"))
# b = int(input("enter a number:"))
# c = int(input("enter a number:"))
# if (a+b+c)==180:
#     print("valid triangle")
# else:
#     print("invalid triangle")

# per = int(input("enter per"))
# if per > 0 and per < 33:
#     print("fail")
# elif per > 33 and per < 45:
#     print("C")
# elif per > 45 and per < 60:
#     print("B")
# elif per > 60 and per <=100:
#     print("A")
# else:
#     ("Invalid percentage")

# sl = int(input("enter salary:"))
# if sl >= 5000 and sl < 25000:
#     print("pune")
# elif sl >=25000 and sl < 50000:
#     print("clerk")
# elif sl >= 50000 and sl < 100000:
#     print("officer")
# elif sl >= 100000 and sl < 150000:
#     print("Manager")
# else:
#     print("not an employee")


# u = unit and r = rate
u = int(input("enter the unit:"))
if u > 0 and u < 100:
    r=5
elif u >100 and u < 300:
    r=8
elif u>= 300 and u < 500:
    r=12
else:
    r = 15
    
bill = u * r
gst = (bill *18)/100 # 18 per gst
totalbill = bill + gst
print(f"total unit consume = {u}")
print(f"rate per unit= {r}")
print(f"bill generated = {bill}")
print(f"gst apply ={gst}")
print(f"total amount payable = {totalbill}")
