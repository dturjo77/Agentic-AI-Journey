# --- 1A: create and index ---
nums = [10, 20, 30, 40, 50]
print(nums[0])       # 10  (first)
print(nums[-1])      # 50  (last; negative counts from the end)
print(len(nums))     # 5

# --- 1B: slicing [start:stop:step], stop is EXCLUDED ---
print(nums[1:4])     # [20, 30, 40]
print(nums[:3])      # [10, 20, 30]
print(nums[2:])      # [30, 40, 50]
print(nums[::2])     # [10, 30, 50]  every 2nd item
print(nums[::-1])    # reversed copy
copy = nums[:]       # shallow copy of the whole list

# --- 1C: modify ---
nums[0] = 99                 # change by index
nums.append(60)              # add to end
nums.insert(1, 15)           # insert at position 1
nums.extend([70, 80])        # add many items
print(nums)

# --- 1D: remove ---
nums.remove(15)              # remove first matching VALUE (error if missing)
last = nums.pop()            # remove and return last item
second = nums.pop(1)         # remove and return item at index 1
del nums[0]                  # delete by index
print(nums, last, second)

# --- 1E: useful methods ---
data = [5, 2, 9, 2, 7]
print(data.count(2))         # 2   how many times
print(data.index(9))         # 2   position of first match
data.sort()                  # sorts IN PLACE, returns None
data.reverse()               # reverses in place
print(data)
print(sorted([3, 1, 2]))     # sorted() returns a NEW list
print(sum(data), min(data), max(data))
print(7 in data)             # membership test

# --- 1F: the aliasing trap ---
a = [1, 2, 3]
b = a            # NOT a copy; both names point to the same list
b.append(4)
print(a)         # [1, 2, 3, 4]  surprise!
c = a.copy()     # a real (shallow) copy
c.append(5)
print(a, c)