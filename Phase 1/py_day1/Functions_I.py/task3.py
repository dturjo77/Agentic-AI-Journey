def describe_pet(animal, name):
    print(f"{name} is a {animal}.")

describe_pet("dog", 4)     # Rex is a dog.
describe_pet("Rex", "dog")     # dog is a Rex.   (wrong order, no error!)

# describe_pet("dog")                  # TypeError: missing 1 required argument
# describe_pet("dog", "Rex", "extra")  # TypeError: takes 2 but 3 were given
print("-" * 40)

def create_user(name, age, city):
    return {"name": name, "age": age, "city": city}

# positional
print(create_user("Ana", 21, "Dhaka"))

# keyword: any order, much clearer
print(create_user(city="Sylhet", name="Rafi", age=23))

# mixed: positional FIRST, then keyword
print(create_user("Mim", age=20, city="Khulna"))

# create_user(name="Ana", 21, "Dhaka")   # SyntaxError: positional after keyword
# create_user("Ana", name="Rafi", age=1, city="x")  # TypeError: multiple values for 'name'