family = {
    "child1" : {
        "name":"Harish",
        "age":18
    },
    "child2" : {
        "name":"Kumar",
        "age":22
    }
}

for i, x in family.items():
    print("section :", i)

    for key, value in x.items():
        print(f"{key} {value}")

