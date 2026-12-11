#for loop
'''1 to 10 for loop'''
# for i in range(1, 11):
#     print(i)

# for i in range(10, 0, -1):
#     print(i)

#square
# n = int(input("enter num of n:"))

# for i in range(10):
#     print(n*n)


#Table
# n= int(input("enter num of n:"))
# for i in range(1,11):
#     print(f"{n} X {i} = {n * i}")

#Even no
# n = int(input("enter the number n:"))
# for i in range(1, n+1):
#     if i % 2 == 0:
#         print(i)

# n= int(input("enter the number of n:"))
# sum = 0
# for i in range(1, n+1):
#     sum = sum + i
# print("total sum =",sum)

# Factorial
# n= int(input("enter the value of n"))
# fact = 1
# for i in range(1, n+1):
#     fact = fact * i
# print(fact)

# prime number
n = int(input("enter the number of n"))
for i in range(2, n+1):
    if n % i == 0:
        break
if n == i:
    print("prime num")
else: 
    print("not prime num")
        

# Fibonacci Series

F1 = -1
F2 = -2
for i in range(1, n+1):
    F = F1 + F2
    print(F, end=" ")
    F1 = F2
    F2 = F
    
    
    
    
    
    
    


