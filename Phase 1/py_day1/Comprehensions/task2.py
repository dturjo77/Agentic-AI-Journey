nums = list(range(1, 21))

# --- 2A: filter only ---
evens = [n for n in nums if n % 2 == 0]
print(evens)

# --- 2B: filter + transform ---
even_squares = [n ** 2 for n in nums if n % 2 == 0]
print(even_squares)

# --- 2C: multiple conditions ---
print([n for n in nums if n % 2 == 0 and n % 3 == 0])   # [6, 12, 18]
print([n for n in nums if n > 5 if n < 10])             # chained ifs = AND

# --- 2D: filter strings ---
words = ["apple", "kiwi", "banana", "fig", "cherry"]
print([w for w in words if len(w) > 4])
print([w for w in words if w.startswith("b") or w.endswith("y")])
print([w for w in words if "a" in w])