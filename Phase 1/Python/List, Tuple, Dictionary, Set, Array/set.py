# --- 4A: create and basic ops ---
s = {1, 2, 3, 3, 2}
print(s)                     # {1, 2, 3}: duplicates vanish
empty = set()                # NOT {}, that makes an empty dict
s.add(4)
s.discard(10)                # no error if missing
# s.remove(10)               # KeyError if missing
print(2 in s)                # very fast lookup

# --- 4B: remove duplicates from a list ---
emails = ["a@x.com", "b@x.com", "a@x.com"]
unique = list(set(emails))   # order is NOT preserved
print(unique)
print(list(dict.fromkeys(emails)))   # unique AND keeps order

# --- 4C: set maths ---
python_class = {"Ana", "Rafi", "Mim"}
sql_class = {"Rafi", "Tuhin", "Mim"}
print(python_class | sql_class)   # union: in either
print(python_class & sql_class)   # intersection: in both
print(python_class - sql_class)   # difference: only in Python
print(python_class ^ sql_class)   # symmetric diff: in exactly one
print({"Ana"} <= python_class)    # subset test