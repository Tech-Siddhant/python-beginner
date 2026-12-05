"""A spam comment is defined as a text containing following keywords:
“Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program
to detect these spams."""

p1 = "Make a lot of money"
p2 = "buy now"
p3 = "subscribe this"
p4 = "click this"

message = input ("enter the comment ")

if(message.lower() in p1.lower() or message.lower() in p2.lower() or message.lower() in p3.lower() or message.lower() in p4.lower()):
# we use .lower because python is case sensitive    
    print ("this comment is spam ")
    
else :
    print ("this is safe ")
    
    
    

    
    
    
    
    

