""""""
import requests
response = requests.get("https://example.com")
print(response.status_code)


"""
Comments will go here
"""
print("Comments added")
long_dash = "-"*15
print(long_dash)
power = 10 ** 2
print(power)
print(long_dash)

#fstrings
name = "Ram"
string = f"hi there, my name is {name}"

#Control Statements
temperature = 22
if temperature > 25:
    print("Its hot")
else:
    print("Its normal")

#Loops go here
for i in range(5):
    print(i)

for i in range(1, 5):
    print(i)

for i in range(1, 5, 2):
    print(i)

#Data structures go here
my_list = [123, "Ram", 44, "Hyderabad", True]

for item in my_list:
    print(item)

my_list.append("India")
my_list.remove(44)
my_list.insert(2,43)

#Dictionary
my_data = {
    "name":"Ram",
    "age":"43",
    "id":123,
    "address":"Hyderabad"
    }
my_data["license"] = True

#Sets
my_set = set()
my_set.add("Ram")
my_set.add(43)
my_set.add("Ram")

#Functions will go here
def greet():
    print("Hello, this is the first function")

greet()

def greet_with_message(message):
    print(message)
greet_with_message("hello, this is a second message!")

def greet_to(first_name, last_name):
    print(f"hello, {first_name} {last_name}")


greet_to(first_name="Ram", last_name="Suddewar")
greet_to("Ram", "Suddewar")

#Modules and Packages will come here

"""
Module is a library class, and package is multiple modules
"""
import math
num = 153
print(f"SQRT of {num} is :{math.sqrt(num)}")


#import only specific functions from the package
from math import ceil, sqrt
ex_num = 15.89
ex2_num = 16
print(f"SQRT of {ex2_num} is :{sqrt(ex2_num)}")
print(f"Ciel of {15.89} is :{ceil(15.89)}")