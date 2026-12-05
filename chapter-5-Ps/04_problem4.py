s = set()
s.add(20)
s.add(20.0)
s.add('20')

print (s)
print (len(s))

# because python sees 20 and 20.0 as same number thus sets doesnt repeat value 
