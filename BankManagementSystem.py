'''python Bank Management System using Functions and Loop
This program includes three functions:
1 deposit() - Add money to the balance.
2 withdrow() - withdraw money from the balance
3 check_balance() - display the current balance
'''
balance = 5000
def deposit():
    global balance
    amount = int(input("enter deposit amount: "))
    balance += amount
    print("Amount deposited successfully")
    print("Total balance =", balance)
    
def withdraw():
    global balance
    amount = int(input("enter withdrawal amount: "))
    
    if amount <= balance:
        balance -= amount
        print("withdrawal successful !")
    else:
        print("Insufficient balance !")


def check_balance():
    print("your current balance is", balance)
    
while True:
    print("\n ========BANK MENU =========== ")
    print("1.Deposit")
    print("2.withdraw")
    print("3.check Balance")
    print("4. Exit")
    
    choice = input("Enter your choice")
    
    if choice == "1":
        deposit()
        
    elif choice == "2":
        withdraw()
        
    elif choice == "3":
        check_balance()
        
    elif choice == "4":
        print("thank you for using our bank !")
        break
    
    else:
        print("Invalid choice! Try again.")

