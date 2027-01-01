# pypi request pip install requests
import requests

api_url = "https://jsonplaceholder.typicode.com/todos/1"
response = requests.get(url=api_url)
print(response.status_code)
print(response.json())

#json javascript object notation is a lightweight data interchange format that is easy for humans to read and write and easy for machines to parse and generate. It is based on a subset of the JavaScript Programming Language, Standard ECMA-262 3rd Edition - December 1999. JSON is a text format that is completely language independent but uses conventions that are familiar to programmers of the C-family of languages, including C, C++, C#, Java, JavaScript, Perl, Python, and many others. These properties make JSON an ideal data-interchange language.

for key,value in response.json().items():
     if key == "userId":
         print(f'Key: {key} Value: {value}') #to get the value of the key in the dictonary  
    #if value in [100,200,300,400,500]:
     #   print("User found")