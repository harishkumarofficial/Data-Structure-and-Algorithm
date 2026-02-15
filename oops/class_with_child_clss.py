# While defining the child class that class having the parent class as the parameter of the child class

# Parent class
class Parent:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    #
    # def __str__(self):
    #     return  f"{self.name}"

    def print_name(self):
        print (f"{self.name}")

class Student(Parent):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def _print_altered_name(self):
        print(f"{self.name} {self.grade}")

value = Student("Kumar", 19, 1)
# print(value.grade)
value.print_name()
value._print_altered_name()
