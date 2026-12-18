# --- 3A: create, read, write ---
student = {"name": "Ana", "age": 21, "city": "Dhaka"}
print(student["name"])               # KeyError if key is missing
print(student.get("phone"))          # None if missing (safe)
print(student.get("phone", "N/A"))   # custom default

student["age"] = 22                  # update
student["email"] = "ana@x.com"       # add new key
print(student)

# --- 3B: remove ---
removed = student.pop("city")        # remove key, return its value
del student["email"]
print(removed, student)

# --- 3C: views and iteration ---
print(student.keys())
print(student.values())
print(student.items())
for key, value in student.items():
    print(f"{key}: {value}")

# --- 3D: checking and merging ---
print("name" in student)             # checks KEYS, not values
student.update({"age": 23, "grade": "A"})   # merge/overwrite
print(student)
merged = {"a": 1} | {"b": 2}         # merge operator (Python 3.9+)

# --- 3E: setdefault and counting ---
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)                        # {'b': 1, 'a': 3, 'n': 2}

groups = {}
for word in ["apple", "avocado", "banana", "blueberry", "cherry"]:
    groups.setdefault(word[0], []).append(word)   # create list if missing
print(groups)

# --- 3F: sorting a dict ---
marks = {"Ana": 78, "Rafi": 91, "Mim": 65}
by_mark = sorted(marks.items(), key=lambda kv: kv[1], reverse=True)
print(by_mark)                       # list of (name, mark) tuples