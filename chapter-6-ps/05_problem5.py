# Write a program which finds out whether a given name is present in a list or not.

list = ["harry", "groot", "siddhant", "yash"]

name = input("enter the name").lower()  # we use this because python is case sensitive

if name in list:
    print("your name is in the list")
else:
    print("your name is not in the list")