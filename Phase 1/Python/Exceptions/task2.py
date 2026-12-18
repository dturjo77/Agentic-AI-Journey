# Run each line ONE AT A TIME (uncomment one, run, read the traceback, re-comment)

# int("abc")                  # ValueError       right type, wrong value
# "5" + 5                     # TypeError        wrong type for the operation
# [1, 2, 3][10]               # IndexError       position doesn't exist
# {"a": 1}["b"]               # KeyError         key doesn't exist
# 10 / 0                      # ZeroDivisionError
# undefined_name              # NameError        name was never defined
# open("nope.txt")            # FileNotFoundError
# None.upper()                # AttributeError   'NoneType' has no attribute 'upper'
# int(None)                   # TypeError
# "abc".foo()                 # AttributeError   method doesn't exist
# import notamodule           # ModuleNotFoundError (a kind of ImportError)
# for i in 5: pass            # TypeError        'int' object is not iterable
# float("1,5")                # ValueError
# (1, 2)[0] = 9               # TypeError        tuple is immutable