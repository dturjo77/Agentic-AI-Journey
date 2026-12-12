# --- 1A: indexing and slicing ---
s = "Python Programming"
print(s[0])          # P
print(s[-1])         # g
print(s[0:6])        # Python
print(s[7:])         # Programming
print(s[::-1])       # reversed
print(len(s))        # 18
# s[0] = "J"         # TypeError: strings are immutable
print("-" * 20) 
         
# --- 1B: immutability in action ---
s2 = s.replace("Python", "Java")   # returns a NEW string
print(s, "|", s2)                  # original unchanged
print("-" * 20)

# --- 1C: operators ---
print("ab" + "cd")       # concatenation
print("ab" * 3)          # repetition: ababab
print("Py" in s)         # True
print("-" * 50)          # handy separator line