class PersonDetails:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def _return(self):
        return f"{self.name}"

class Student(PersonDetails):
    pass

stu1 = Student("harish", 19)
print("stu1:", stu1._return())