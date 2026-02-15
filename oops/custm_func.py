class CustomFunction:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def _custom_func_return(self):
        return print(f"{self.name} and your age is {self.age}")

output = CustomFunction("harish", "2")
print("output:", output)
output._custom_func_return()
