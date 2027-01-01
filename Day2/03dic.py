info={
   name: "03dic",
   qualification: "python",
    email: "saurabhd7721@gmail.com",
    age: 22,
    married: true,
    favorite_languages: ["python", "java", "javascript",18],
}
print(f'Name: {info["name"]}')
# to save from error
print(f'Qualification: {info.get("qualification","not found")}')
info.update({"qualification":"python3"})
# update for dictonary
print(f'Information: {info}')
print(dir(info)) #dir function gives us all the methods of the dictonary
#print(infor.extend.__doc__)  doc is doc string which gives us the description of the method

for info_key,value in info.items():
    print(f'Key: {info_key} Value: {value}') #to get the value of the key in the dictonary