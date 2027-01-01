env = input("Enter your environment name: ")
print("The environment name is ", env)

if env == "prod":
    print("This is production environment")
elif env == "dev":
    print("This is development environment")    
else:
    print("This is unknown environment")

# ==, !=, >, <, >=, <=
# = assignment, == comparison
# === is not used in python, it is used in javascript


# range(start,end,increment/decrement)
for i in range(1, 5):
    print("Hello world")


name= "Saurabh"
while name== "Saurabh":
    print("Saurabh")
    name= "Alice"
    print("This is out of loop")