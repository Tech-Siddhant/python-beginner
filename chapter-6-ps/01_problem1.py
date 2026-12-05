# Write a program to find the greatest of four numbers entered by the user

a = int (input ("enter the no "))
b = int (input ("enter the no "))
c = int (input ("enter the no "))
d = int (input ("enter the no "))

if (a>b and a>c and a>d):
    print ("the greater no is ", a)
    
elif (b>a and b>c and b>d):
    print ("the greater no is", b)
    
elif (c>a and c>b and c>d):
    print ("the greater no is", c)
    
else:
    print ("the greater no is", d)
    
