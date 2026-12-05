
"""break statement"""

for i in range (0,80):
    print (i)
    if (i==10):
        break  # only print upto the 10 value
    
# this will break the loop and function only print upto 10

""" continue statement"""

for i in range (5,30,5):
    if (i==15):
        continue # skip the 15 value
    print (i)
    
# this will skipped one value in the loop print ie. 15
  
"""pass statement"""

l = [1,7,8]

for item in l:
    pass

# without pass the program will throw an error 

