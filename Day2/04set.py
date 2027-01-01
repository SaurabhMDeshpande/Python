setexample = {1, 2, 3, 4, 5}
print(type(setexample))
setexample.add(6) #add method adds an item to the set
print(setexample)   

info={}   # empty dictionary
days=set()
days = {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"}
print(type(days))

# set duplicate values are not allowed in set

nums=[1,2,1,2,1,2,12,12,1,2,1,2,12,2]
nums = list(set(nums)) 
print(nums) #set removes the duplicate values from the list