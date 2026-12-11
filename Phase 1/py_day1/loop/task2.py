for i in range(5):
    print(i, end="")
print()

for i in range(1, 6):
    print(i, end="")
print()

for i in range(10, 0, -2):
    print(i, end="")
print()

colors = ["red", "green", "blue", "yellow"]
for i in range(len(colors)):
    print(f"Color {i+1}: {colors[i]}")

for i, color in enumerate(colors, start=1):   # preferred
    print(i, color)