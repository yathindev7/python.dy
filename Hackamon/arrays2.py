import array
nums =array.array ('i',[1,2,3,4,5])
print(nums[0])



import array
num = array.array('i',[10,20,30,40])
print


import array
num = array.array('i',[10,20,30,40])
print (num[0])
print (num[-1])

#question2
import array
nums=[10,20,30,40,50]
print(nums[2:5])


#question3 slice with negative index
import array
nums=[10,20,30,40,50,]
print(nums[-5:-2])

#questio4
import array
nums=[10,20,30,40,50,]
#slice with step = 2
print(nums[::2])


#question5
import array
nums=[5,10,15,20,15,30]
print("first_four = , ""nums[:4]")
total = 0
for i in range(4):
    total += nums[i]
print("sum of four elements:",total)