# --- 2A: print vs return ---
def add_print(a, b):
    print(a + b)             # shows it, but gives nothing back

def add_return(a, b):
    return a + b             # hands the value back

x = add_print(2, 3)          # prints 5
print(x)                     # None!  nothing was returned

y = add_return(2, 3)         # nothing printed
print(y)                     # 5
print(add_return(2, 3) * 10) # 50, you can use the result further
print("-" * 20)

# --- 2B: return exits immediately ---
def first_negative(nums):
    for n in nums:
        if n < 0:
            return n         # leaves the function right here
    return None              # reached only if no negative was found

print(first_negative([4, 7, -2, 9]))   # -2
print(first_negative([1, 2, 3]))       # None
print("-" * 20)

# --- 2C: return multiple values (actually a tuple) ---
def min_max(values):
    return min(values), max(values)

low, high = min_max([4, 9, 1, 7])      # unpacking, Module 3
print(low, high)
result = min_max([4, 9, 1, 7])
print(result, type(result))            # (1, 9) <class 'tuple'>
print("-" * 20)

# --- 2D: return a list or a dict ---
def split_even_odd(nums):
    evens = [n for n in nums if n % 2 == 0]
    odds = [n for n in nums if n % 2 != 0]
    return {"even": evens, "odd": odds}

print(split_even_odd([1, 2, 3, 4, 5]))
print(type(split_even_odd([1, 2, 3, 4, 5])))