#write a programm to add,subtraction,multiply ,division 
num1=int(input("enter a value of a : "))    

num2=int(input("enter a value of b: "))
adittion = (num1 + num2)
subtraction = (num1 - num2)
multiplication = (num1 *  num2)
#division
if num2 !=0:
    division = (num1 / num2 )
else:
    devision = "undefined (can not divide by zero )"

print(f" adittion: {num1} + {num2}= {adittion}")
print(f" subtraction: {num1} - {num2}= {subtraction}")
print(f" multiplication: {num1} * {num2}= {multiplication}")
print(f" division: {num1} / {num2}= {division}")


