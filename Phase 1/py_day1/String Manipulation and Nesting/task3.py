name, score, price = "Ana", 87.456, 1234567.891

# f-strings (preferred)
print(f"{name} scored {score}")
print(f"{score:.1f}")            # 87.5   (1 decimal)
print(f"{price:,.2f}")           # 1,234,567.89   (thousands separator)
print(f"{name:>10}|{name:<10}|{name:^10}|")   # right, left, center
print(f"{5:03d}")                # 005
print(f"{0.256:.1%}")            # 25.6%
print(f"{name!r}")               # 'Ana' (repr form, great for debugging)
print(f"{2 + 3 = }")             # 2 + 3 = 5  (self-documenting, 3.8+)

# older styles you'll meet in other people's code
print("Hi %s, you are %d" % ("Ana", 21))
print("Hi {}, you are {}".format("Ana", 21))