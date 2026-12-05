s = {8, 7, 12, "Harry", [1,2]}

print (s)

# no we cant update list in sets as sets doesnt follow indexing so they dont know where to change 
# even list should no be in sets because its mutable element and sets contains immuatable element
# so it gives error in output 


"""
output-
s = {8, 7, 12, "Harry", [1,2]}
        ^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: cannot use 'list' as a set element (unhashable type: 'list')
"""  