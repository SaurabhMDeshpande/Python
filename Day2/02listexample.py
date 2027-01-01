#list is sequence of items in a particular order
#list is mutable mutable means we can change the items in a list

#list is collection of different data types 
# data structures are used to store data in a particular
#  format so that we can use it later
# list,set,tuple,dictionary are data structures in python
a=[1,2,3,4,5,True,False,"hello",1.2]
print(type(a))
a.append(6) #list
print(a)

clouds = list() #list constructor
print(type(clouds))
clouds.append("AWS")
clouds.append("Azure")
print(len(clouds))
print("world leader is cloud is",clouds[0])
print("world leader is cloud is",a[4]) 
print("world leader is cloud is",clouds[-1]) #last item in the list

#print(dir(clouds)) #dir function gives us all the methods of the list
#print(clouds.extend.__doc__)

for cloud in clouds:
    if cloud == "AWS":
        print("world leader is cloud is",cloud)
        print(f"Index of {cloud} is {clouds.index(cloud)}") #index method gives us the index of the item in the list
    else:
        print("world leader is cloud is",cloud)
