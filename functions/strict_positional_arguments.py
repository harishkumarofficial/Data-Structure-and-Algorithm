def f(x, /, *args):
    print("x:", x) # positional only arguments
    print("args:", args) # arbitrary

f(1, 2, 3)  # prints x: 1, args: (2, 3)
