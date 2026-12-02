'''Calculating RS and Amount'''
amt = int(input("enter the amount:"))
if amt >= 500:
    n500 = amt // 500
    print("500 rs note",n500)
    amt = amt % 500
if amt >= 200:
    n200 = amt // 200
    print("200 rs note",n200)
    amt = amt % 200
if amt >= 100:
    n100 = amt // 100
    print("100 rs note",n100)
    amt = amt % 100
if amt >= 50:
    n50 = amt // 50
    print("50 rs note",n50)
    amt = amt % 50
if amt >= 20:
    n20 = amt // 20
    print("20 rs note",n20)
    amt = amt % 20
if amt >= 10:
    n10 = amt // 10
    print("10 rs note",n10)
    amt = amt % 10
if amt >= 5:
    n5 = amt // 5
    print("5 rs note",n5)
    amt = amt % 5
if amt >= 2:
    n2 = amt // 2
    print("2 rs note",n2)
    amt = amt % 2
if amt >= 1:
    n1 = amt
    print("1 rs note",n1)