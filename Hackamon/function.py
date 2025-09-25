# def greet(name="ronaldo"):
#     print("hello",name)
# greet()
# greet("yathin")
# #6

# #the function should return the factorial of n
# n1=int(input("enter first number"))
# n2=int(input("enter second number"))
# n3=int(input("enter third number"))

# def largest_of_three(a,b,c):
#     if a >= b and a >= c:0





#high order function 
from functools import reduce
def add(x,y):
    return x+y
numbers = [1,2,3,4,5]
sum_numbers = (reduce/add,numbers)
print(sum_numbers)