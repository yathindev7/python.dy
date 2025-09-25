#list to  tuple 
my_list=[1,2,3,4]
my_tuple = tuple(my_list)
print(my_tuple)

#tuple to list
my_tuple=(5,6,7,)
my_list=list(my_tuple)
print(my_list)

#list to set
my_list=[1,2,2,3,3,4]
my_set=set(my_list)
print(my_set)
print(type(my_set))


#set to list
my_set=[7,10,11]
my_list=list(my_set)
print(my_list)
print(type(my_list))

#Dictionary list of keys
student={'Name':'john','age':'20'}
values_list=list(student
                 .values())
print(values_list)

#dictionary list of items
student = {'name':'john','age':20}
items_list=list(student.items())
print(items_list)

