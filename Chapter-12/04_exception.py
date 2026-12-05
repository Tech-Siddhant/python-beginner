try:
    a = int(input("Hey, Enter a number: "))
    print(a)
# try using except block to handle the error
# i dont want my program to crash if user enters a string instead of a number it should print a message and continue the program

except ValueError as v: 
    print("Heyyyy")
    print(v)
    
except Exception as e:
    print(e) 

print("Thank You")