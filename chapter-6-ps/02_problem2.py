""" Q. Write a program to find out whether a student has passed or failed if it requires a
total of 40% and at least 33% in each subject to pass. Assume 3 subjects and
take marks as an input from the user."""

a = int (input("enter marks 1 "))
b = int (input ("enter marks 2 "))
c = int (input ("enter marks 3 "))
 
# now total percentage

total_percentage = (100*(a + b + c))/300

if ((a or b or c) < 33):
    print ("hag diya student is failed")
    
elif ((a or b or c)>100):
    print ("chuiya hai kya invalid marks")
    
elif (total_percentage > 40):
    print ("cheers bhaisab you are passed")
    
    
else:
    print ("pura hag diya you are failed")
    


