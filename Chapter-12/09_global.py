a = 89

def fun(): 
    global a
    a = 3
    # if we want to use the global variable inside the function we need to use the global keyword
    print(a)


fun() # 3 will print because the local variable a is used inside the function fun
# if global keyword is used then the global variable a will be used inside the function fun and 89 will print
print(a)