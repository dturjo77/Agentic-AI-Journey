# --- 4A: function as a variable ---
def shout(text): return text.upper() + "!"
def whisper(text): return text.lower() + "..."

speak = shout                      # no parentheses: same function, new name
print(speak("hello"))

# --- 4B: function inside a list/dict ---
styles = {"loud": shout, "quiet": whisper}
for name, fn in styles.items():
    print(name, "->", fn("Python"))

choice = "quiet"
print(styles[choice]("Hi"))        # a dict can replace a long if/elif chain

# --- 4C: pass a function as an argument ---
def apply_twice(func, value):
    return func(func(value))

def add_ten(n): return n + 10
print(apply_twice(add_ten, 5))     # 25
print(apply_twice(shout, "hey"))

def apply_to_all(func, items):
    return [func(item) for item in items]

print(apply_to_all(len, ["a", "bb", "ccc"]))
print(apply_to_all(str.upper, ["a", "b"]))
print("-"*20)


students = [
    {"name": "Ana",  "marks": 78},
    {"name": "Rafi", "marks": 91},
    {"name": "Mim",  "marks": 65},
]

def get_marks(s): return s["marks"]

# sorted / min / max accept key=function
print(sorted(students, key=get_marks))
print(max(students, key=get_marks)["name"])
print(sorted(["banana", "kiwi", "apple"], key=len))

# map: apply a function to every item (lazy, wrap in list)
print(list(map(str.upper, ["a", "b"])))

# filter: keep items where the function returns True
def passed(s): return s["marks"] >= 70
print(list(filter(passed, students)))