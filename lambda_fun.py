# lambda function is nothing but kind of the --> lambda arguments: expression


people = [
    {'name': 'Raj', 'age': 30},
    {'name': 'Anu', 'age': 25}
]

sorted_people = sorted(people, key=lambda x: x['age'])
