
f = open("file.txt")

print(f.read())

f.close()

# the same statement can be written using with statement 

with open("file,txt") as f:
    print (f.read())

# you dont have to explicitily close the file 