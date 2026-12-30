# Write a program which finds whether a given name is present in a list or not

s=["Harry", "Rohan", "Shubham", "Divya"]

name = input("Enter your name: ")

if(name in s):
    print("Your name is in the list")
else:
    print("Your name is not in the list")