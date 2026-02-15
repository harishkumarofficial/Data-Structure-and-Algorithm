# Inside the class defined method/function can be use it in  the chile classes as well
from symtable import Class

class Animal:
    def sound(self):
        print("Some Sound")

class Dog(Animal):
    def sound(self):
        print("Cow Cow")

class test(Animal):
    pass

value = test()
value.sound()
