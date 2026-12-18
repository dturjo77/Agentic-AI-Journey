# --- Part 1: variables and types ---
name = "Sudipta"        # str  -> text
age = 25                # int  -> whole number
height = 5.7            # float -> decimal number
is_student = True       # bool -> True or False (capital T/F!)
nothing = None          # None -> "no value yet"

# type() tells you what kind of value a variable holds
print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))
print(nothing, type(nothing))

# f-strings: put variables inside text with {}
print(f"{name} is {age} years old.")

# Arithmetic
print(7 + 2)    # 9
print(7 / 2)    # 3.5  (true division always gives float)
print(7 // 2)   # 3    (floor division)
print(7 % 2)    # 1    (remainder, great for even/odd checks)
print(7 ** 2)   # 49   (power)



# --- Part 2: input and conversion ---
user_name = input("Your name: ")
birth_year_text = input("Your birth year: ")   # this is a str!

# "2000" + 1 would crash, because str + int is invalid.
birth_year = int(birth_year_text)              # convert str -> int
age_now = 2026 - birth_year

print(f"Hello {user_name}, you are about {age_now} years old.")

# Useful conversions
print(int("42"))        # 42
print(float("3.5"))     # 3.5
print(str(100))         # "100"
print(bool(0), bool(5), bool(""), bool("hi"))



# --- Part 3: comparison and logic ---
a = 10
b = 3

print(a == b)    # equal?            False
print(a != b)    # not equal?        True
print(a > b)     # greater?          True
print(a <= b)    # less or equal?    False

# Logical operators
print(a > 5 and b > 5)    # both must be True  -> False
print(a > 5 or b > 5)     # at least one True  -> True
print(not (a > 5))        # flips the result   -> False

# Chained comparison (Python special, very readable)
score = 72
print(50 <= score < 80)   # True

# Membership test
print("a" in "banana")            # True
print("z" not in "banana")        # True



# --- Part 4: decisions ---
score = int(input("Enter your score (0-100): "))

if score >= 80:
    grade = "A"
elif score >= 60:
    grade = "B"
elif score >= 40:
    grade = "C"
else:
    grade = "F"        # runs only if all conditions above were False

print(f"Score {score} -> Grade {grade}")

# Order matters! If you put `score >= 40` first,
# a score of 90 would get "C". Python stops at the first True.

# Nested condition + logical operator
age = 20
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
elif age >= 18 and not has_id:
    print("Bring your ID")
else:
    print("Too young")

# One-line conditional expression (ternary)
status = "pass" if score >= 40 else "fail"
print(status)



# --- Part 5: tiny ticket price calculator ---
age = int(input("Age: "))
is_student = input("Student? (yes/no): ").strip().lower() == "yes"
# .strip() removes spaces, .lower() makes text lowercase,
# then == "yes" turns it into True/False

if age < 5:
    price = 0
elif age < 18 or is_student:
    price = 50
elif age >= 60:
    price = 40
else:
    price = 100

print(f"Ticket price: {price} BDT")
