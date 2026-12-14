# --- 3A: the basic shape ---
try:
    number = int(input("Enter a number: "))
    print("Double:", number * 2)
except ValueError:
    print("That was not a valid number.")

print("Program continues...")        # runs either way
print("-" * 40)

# --- 3B: what gets skipped ---
try:
    print("step 1")
    x = int("abc")                    # exception here
    print("step 2")                   # NEVER runs
except ValueError:
    print("caught")
print("-" * 40)

# --- 3C: catching the exception object for details ---
try:
    int("abc")
except ValueError as e:
    print("Error type:", type(e).__name__)
    print("Message:", e)
print("-" * 40)

# --- 3D: several except blocks, specific first ---
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except TypeError:
        print("Both values must be numbers")
    return None

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "2"))
print("-" * 40)

# --- 3E: one handler for several types ---
try:
    value = {"a": [1, 2]}["a"][5]
except (KeyError, IndexError) as e:
    print("Lookup failed:", repr(e))