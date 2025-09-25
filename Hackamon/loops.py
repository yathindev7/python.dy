#prints number 5,6,7
# for i in range (5,8):

#     print(i)

# #printing a multiplication table num =7

#     print (f" multiplication table for {"num"} ")
#     for i in range (1,11):
#         print(i)

#1 calculate the sum of numbers 

# 2 print even numbers from 2 to 10: 2,4,6,8,10
# for i in range (2,11,1):

#     print(i)

#3 whileloop WAP TO COUNTDOWN 
#counting from 1 to 7
# counter=1                   #intilization
# while counter <=7:          #condition
#     print(f"count is : {counter}")
#     counter+=1
#     print("loop finished")



#4 W.A.P 0AREA OF TRIANGLE , SQUARE AND CIRCLE 






#5 WAP THAT TAKES AN INPUT THAT NO OF ELECTRICITYUNITS CONSUMED . CALCULATE THE BILL BASED ON THE FOLLOWING 


units=int(input("enter no of units consumed: "))
if units >1 <=100:
    print(units*5)
elif units >101 <=200:
    print(7*units)
elif units >201 <=300:
    print(10*units)

else:
    print("invalid units")
    print(f"{units} counsumed,  :{units}")


#8/9/2025
# to check if it is a prime number
num = int(input("enter a number: "))
count = 0
for i in range(1,num+1):
    if(num%i==0):
        count+=1
if(count==2):
        print("it is prime number")
else:
        print("it is not a prime number")



count = 0
num = 2
print("first 10 prime numbers")
while count < 10:
     is_prime = True
     for i in range(2,num):
          if num % i == 0:
               is_prime = False
               break
          
          if is_prime:
               print(num, end =" ")
               count +=1
               num+=1















i = 1
while i < 6:
  print(i)
  if (i == 3):
    break
  
