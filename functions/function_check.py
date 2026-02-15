# def example(*args):
#     print(args)
#
# example("harish", "kumar")


# def example(a, *args):
#     print(a)      # required argument
#
# example()

def custom_greeting(name, greeting="Hello", punctuation="!"):
    print(f"{greeting} {name} {punctuation}")

custom_greeting("kumar", greeting="summa") # here name is the positional arguments other two is the keyword arguments

