# function
# def show():
#     print("welcome to function")
# show()

# def add():
#     a=int(input("enter a : "))
#     b=int(input("enter b : "))
#     c = a + b
#     print(c)
# add()

'''simple Interest'''
# def sp():
#     r = int(input("enter r:"))
#     p = int(input("enter p :"))
#     t = int(input("enter  t :"))
#     sp = (r*p*t)/100
#     print(sp)
# sp()
    
'''Map Function'''
# def result():
#     j,c,p,dbms,os =map(int,input("enter marks of five sub").split())

#     total= j+c+p+dbms+os
#     per = total/5
#     print(f"total marks={total}")
#     print(f"percentage={per}")
# result()

'''Perfect Number ex= 1+2+3=6 all three no divisible by all 3 number'''
# def perfect():
#     sum = 0
#     n = int(input("enter the no to check no is perfect or not"))
#     for i in range(1, n):
#         if n%i == 0:
#             sum += i
#     if sum == n:
#             print("perfect no")
#     else:
#             print("not perfect no")
# perfect()

# '''spy Number'''
# def spy(n):
#     sum = 0
#     product = 1
#     while(n > 0):
#         r = n % 10
#         sum +=  r
#         product *= r
#         n = n // 10
#     if sum == product:
#         print("spy No")
#     else:
#         print("not spy No")
# spy(123)



