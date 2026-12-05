def myFunc():
    print("Hello world!")



if __name__ == "__main__":
    # If this code is directly executed by running the present/current file then only this block will run
    # if this file is imported in another file then this block will not run 
    print("We are directly running this code")
    myFunc()
    print(__name__)