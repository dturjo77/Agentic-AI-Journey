point = (23.8, 90.4)          # (latitude, longitude)
print(point[0])
# point[0] = 1                # TypeError: tuple doesn't support item assignment

# Unpacking: assign each item to a name
lat, lon = point
print(lat, lon)

# Single-item tuple needs a trailing comma
one = (5,)
not_tuple = (5)               # this is just the int 5
print(type(one), type(not_tuple))

# Functions returning multiple values return a tuple
def min_max(values):
    return min(values), max(values)

lo, hi = min_max([4, 9, 1])
print(lo, hi)

# Swap without a temp variable
x, y = 1, 2
x, y = y, x
print(x, y)

# Tuples can be dict keys (lists cannot)
grid = {(0, 0): "start", (2, 3): "goal"}
print(grid[(2, 3)])

# Starred unpacking
first, *middle, last = (1, 2, 3, 4, 5)
print(first, middle, last)    # 1 [2, 3, 4] 5