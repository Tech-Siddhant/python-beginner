# 5. Write a program to find the sum of first n natural numbers using while loop.

n = int (input ("enter the number "))

i = 1
sum = 0

while (i<=n):
    sum += i  # can also be written as sum = sum + i
    i+=1      # increases by one in every loop
    


print (f"the sum of first {n} number is ", sum)