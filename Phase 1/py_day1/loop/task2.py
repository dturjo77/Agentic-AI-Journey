# --- 2A: range variants ---
for i in range(5):                # 0,1,2,3,4
    print(i, end=" ")
print()
for i in range(1, 6):             # 1..5
    print(i, end=" ")
print()
for i in range(10, 0, -2):        # 10,8,6,4,2 (counting down)
    print(i, end=" ")
print()

# --- 2B: the wrong way vs. the right way to get indexes ---
colors = ["red", "green", "blue"]
for i in range(len(colors)):      # works but clumsy
    print(i, colors[i])

for i, color in enumerate(colors, start=1):   # preferred
    print(i, color)

# --- 2C: loop over two lists together ---
names = ["Ana", "Rafi", "Mim"]
marks = [78, 91, 65]
for name, mark in zip(names, marks):          # pairs items by position
    print(f"{name}: {mark}")