'''# python scopes are we can defined as the L E G B

# Local
"Local variable inside the function"

# E - Enclosing
"Variables are defined as the outer function using nonlocal keyword based we can edit it"

# G - Global
"Defined as the globally we can use it from anywhere"

# B - Build in
"Build in functions like print(), len()'''

msg = "I am Global"
def outer():
    msg = "I am outer" # Enclosing
    def middle():
        msg = "I am middle" # another enclosing
        def inner():
            nonlocal msg # Refer to nearest varible refer to "I am middle"
            msg = "I am in inner (Changed Middle)"
            print("Inner:", msg)
        inner()
        print("Middle After Inner()", msg)
    middle()
    print("Outer after middle", msg)

outer()
print("Global after outer():", msg)
