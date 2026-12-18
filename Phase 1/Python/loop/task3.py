student = {"name": "Ana", "age": 21, "city": "Dhaka"}

for key in student:
    print(key)

print("----------------")
for key in student:
    print(key, student[key])

print("----------------")
for value in student.values():
    print(value)

print("----------------")
for key, value in student.items():        
    print(f"{key} -> {value}")