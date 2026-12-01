# '''check whether a number is even or odd'''
# num = int(input("enter a number"))
# even_num ="even" if num%2==0 else "odd"
# print(even_num)

# '''check whether a number is positive or negative'''
# num = int(input("enter a number:"))
# result = "positive" if num >=0 else "Negative"
# print(result)

# '''find the largest of two numbers'''
# a = int(input("enter a num:"))
# b = int(input("enter a num:"))
# result= "a" if a > b else b
# print(result)

# '''Nested ternary opearter'''
# a = int(input("enter no a:"))
# b = int(input("enter no b:"))
# c = int(input("enter no c:"))
# result ="a is max" if a>b and a>c else "b is max" if b>a and b>c else "c is max" if c>a and c>b else "a b c are equal"
# print(result)

# '''Negative and positive'''
# no = int(input("enter a num:"))
# result= "positive" if no>0 else "Negative" if no<0 else "no is zero"
# print(result)

'''check whether a person is eligible for vote'''
# age = int(input("enter age:"))
# result = "eligible for vote" if age >= 18 else "not eligible"
# print(result)

'''check whether a number is divisible by 5 and 10'''
# num = int(input("enter a num:"))
# result = "divisible by 5 and 10" if num%5==0 and num%10==0 else "not divisible by 5 and 10"
# print(result)

'''check whether a student is passed or failed'''
# marks = int(input("enter marks:"))
# result = "D" if marks > 33 and marks < 45 else "c" if marks > 45 and marks <= 60 else"b" if marks>60 and marks<=80 else "A" if marks >80 and marks <=100 else "fail"
# print(result)