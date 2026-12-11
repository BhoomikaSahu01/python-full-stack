'''age = int(input("enter the age:"))

if age >= 18 and  age <30:
    policy_amt = 15000
elif age >= 30 and age < 40:
    policy_amt = 18000
elif age >= 40 and age < 50:
    policy_amt = 21000
elif age >= 50 and age < 60:
    policy_amt = 25000
elif age >= 60 and age < 70:
    policy_amt = 30000
else:
    print("no policy amt")

bill_gst = (policy_amt *18)/100
print(bill_gst)
total = policy_amt + bill_gst
print(f"total amount:{total}")'''

'''vowel , consonant'''

# ch = input("enter the ch")[0]
# if ch.isalpha():
#     if ch in "aeiouAEIOU":
#         print("vowel")
#     else:
#         print("consonant")
# elif ch.isdigit():
#         print("digit")
# else:
#     print("symbol")
    
# age = int(input("enter the age:"))

# if age >= 18 and  age <30:
#     policy_amt = 15000
# elif age >= 30 and age < 40:
#     policy_amt = 18000
# elif age >= 40 and age < 50:
#     policy_amt = 21000
# elif age >= 50 and age < 60:
#     policy_amt = 25000
# elif age >= 60 and age < 70:
#     policy_amt = 30000
# else:
#     print("no policy amt")
    
# choice = int(input("enter choice (press 1 for bp problem /n press 2 for sugar/n press 3 for heart/n press 4 for bp and sugar /n press 5 for sugar and heart"))

# if choice == 1:
#     amt = 1000
#     print("bp cost =",amt)
# if choice == 2:
#     amt =21000
#     print("sugar =",amt)
# if choice == 3:
#     amt = 5000
#     print("heart =",amt)
# if choice == 4:
#     amt = 3000
#     print("sugar&bp=" ,amt)
# if choice == 5:
#     amt = 4000
#     print("bp & heart=", amt)
# else:
#     print("no insurance")
    
# gst = (policy_amt *18)/100
# total = policy_amt + gst
# print(gst)
# total = policy_amt + gst
# print(f"total amount:{total}")


''' function in even odd'''
# def even_odd():
#     n = int(input("enter no:"))
#     if n % 2 == 0:
#         print("even")
#     else:
#         print("odd")
        
# even_odd()

'''function in two num which is maximum and min'''
# def max_min():
#     a = int(input("enter no:"))
#     b = int(input("enter no:"))
#     if a>b :
#         print("a is greater")
#     elif b>a:
#         print(" b is greater")
        
#     else :
#         print("zero")
        
# max_min()

'''positive negative'''
# def pos_neg():
#     n = int(input("enter n:"))
#     if n > 0:
#         print("positive")
#     elif n < 0:
#         print("negative")
#     else:
#         print("zero")
# pos_neg()

        
'''cp sp'''
def profit():
    sp = int(input("enter sp"))
    cp= int(input("enter cp"))
    if sp > cp:
        print("profit")
    elif cp > sp:
        print("loss")
    else:
        print("no profit")
profit()
        