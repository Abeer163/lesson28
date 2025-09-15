"""Write a program to create a class IOString which consists of a constructor that gives a default value to variable str1. Next up create a method that gets a string as input from the user. Create another method that will print the string in the upper case. Next up create an object and call methods to get everything implemented."""

class IOstring:
    def __init__(self):
        self.str1 = ""
    def get_input(self):
        self.str1 = input("enter a string: ")
    def upper_case(self):
        print("The string for upper case is ", self.str1.upper())
i1 = IOstring()
i1.get_input()
i1.upper_case()

