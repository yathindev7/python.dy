num1=int(input("enter a value"))
num2=int(input("enter a value"))
if num2 == 0:
    print("division by zero is not allowed")
else:
    print("remainder = ", (num1 % num2))
    print("quotient = ", (num1 // num2))