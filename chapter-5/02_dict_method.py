marks = { 
         "harry" :100,
         "Shubham" :54,
         "rohan" : 32,
         0:"harry"
}

print (marks.items())
# output ([('harry', 100), ('Shubham', 54), ('rohan', 32), (0, 'harry')])

print (marks.keys())
# output - (['harry', 'Shubham', 'rohan', 0])

print (marks.values())
# output - ([100, 54, 32, 'harry'])

# dictionary is mutable

marks.update({"harry" : 99, "renuka" : 100}) # value will be updated and also add new value 
print (marks)

print (marks.get("harry")) # prints none 
print (marks["harry"])   # return error 


