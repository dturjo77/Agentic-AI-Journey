from array import array

# 'i' = signed int, 'f' = float, 'd' = double
a = array('i', [1, 2, 3, 4])
a.append(5)
print(a[0], a[-1], a[1:3])    # indexing and slicing work like lists
print(a.tolist())             # convert to normal list
# a.append(2.5)               # TypeError: only ints allowed
# a.append("x")               # TypeError

for x in a:
    print(x * 2, end=" ")
print()

# Memory comparison
import sys
lst = list(range(1000))
arr = array('i', range(1000))
print(sys.getsizeof(lst), sys.getsizeof(arr))   # array is smaller