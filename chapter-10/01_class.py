class employee:
    language = "python"
    company = "Nvidia"
    # this is class in python
    
siddhant = employee() # object initiation 
a = siddhant.language # this is class attribute
siddhant.name = "siddhant" # this is instance/object attribute
siddhant.salary = "30K"    # this is instance/object attribute

roshan = employee()
roshan.name = "roshan"
print (roshan.language)

# here name is instance/object attribute and language is class attribute as language belongs to class employee

