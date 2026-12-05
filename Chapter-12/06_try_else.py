try:
    a = int(input("Hey, Enter a number: "))
    print(a)

    
except Exception as e:
    print(e)
# if an exception occurs, this block will execute

else:
    print("I am inside else")
# if try block runs successfully then only else block will run

finally:
    print("I am inside finally")
# finally block will run no matter what, whether exception occurs or not
# why we use finally block? because inside function ie. def we can use finally block to close the file or database connection
# if we use print without finally inside function then print will not run

def print():
    try:
        a = int(input("Hey, Enter a number: "))
        print(a)

        
    except Exception as e:
        print(e)
    # if an exception occurs, this block will execute

    else:
        print("I am inside else")
    # if try block runs successfully then only else block will run

    finally:
        print("I am inside finally")
        # if we use print without finally inside function then print will not run
