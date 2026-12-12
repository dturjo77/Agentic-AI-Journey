nums = [1, 2, 3, 4, 5, 6]

# Filter form (if at END): drops items
print([n for n in nums if n % 2 == 0])                 # [2, 4, 6]

# Conditional-expression form (if/else at FRONT): keeps every item
print(["even" if n % 2 == 0 else "odd" for n in nums])
# ['odd', 'even', 'odd', 'even', 'odd', 'even']

# Both together: transform, then filter
print([n * 10 if n % 2 == 0 else n for n in nums if n != 3])

# Clamp negatives to zero
temps = [22, -5, 30, -1, 18]
print([t if t >= 0 else 0 for t in temps])             # [22, 0, 30, 0, 18]