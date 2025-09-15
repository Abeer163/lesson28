"""Write a program to create a class with the named employee and create a constructor and destructor. Then, write a function to create an object for that class and delete the object. Make sure you call the function to get everything implemented!"""

class employee:
    def __init__(self):
        print("this is a constructor")
    def __del__(self):
        print("This is a destructor")
def object1():
    e1 = employee()
    return e1
e1 = object1()

