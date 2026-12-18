# --- 4A: the full shape ---
def read_number(text):
    try:
        n = int(text)                 # risky part only
    except ValueError:
        print("invalid:", text)
        return None
    else:
        print("parsed OK")            # only when no exception
        return n
    finally:
        print("done with", repr(text))   # always

print(read_number("42"))
print(read_number("x"))

# --- 4B: finally runs even with return ---
def demo():
    try:
        return "from try"
    finally:
        print("cleanup still runs")

print(demo())

# --- 4C: why else exists: keep the try block small ---
# Worse: a huge try block can hide bugs by catching errors you didn't expect
try:
    n = int(text := "5")
    result = 100 / n                  # a ZeroDivisionError here is caught by accident
except ValueError:
    print("bad number")

# Better: only the risky call is in try, the rest is in else
try:
    n = int("5")
except ValueError:
    print("bad number")
else:
    result = 100 / n                  # a bug here shows up clearly, not hidden
    print(result)

# --- 4D: finally for cleanup (preview of Module 9) ---
f = None
try:
    f = open("data.txt", "w")
    f.write("hello")
except OSError as e:
    print("file problem:", e)
finally:
    if f:
        f.close()                     # always close, even after an error
# (Module 9 shows the cleaner `with open(...)` that does this for you)