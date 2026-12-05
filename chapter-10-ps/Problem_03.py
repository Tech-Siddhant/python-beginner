"""Create a class with a class attribute a; create an object from it and set 
‘a’ directly using ‘object.a = 0’. Does this change the class attribute?"""

class demo:
    a = 4

o = demo()
o.a = 0 # instance attribute is created and set to 0
o.a = 2 # instance attribute is changed to 2

print (o.a)
# here we can say that object attribute is created and change to 2

print (demo.a)
# but we see that class attribute is still 4, so we can say that class attribute is not changed by object attribute.