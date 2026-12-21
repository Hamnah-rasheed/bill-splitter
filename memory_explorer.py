"""Lab 2, Part A: names, objects and memory.
The comment beside each print is the prediction."""
import gc
import sys
import weakref

# 1. Dynamic typing
x = 42
print(type(x).__name__)          # Prediction: int
x = "hi"
print(type(x).__name__)          # Prediction: str

# 2. b = a is not a copy
a = [1, 2, 3]
b = a
b.append(4)
print(a)                         # Prediction: [1, 2, 3, 4]

# 3. == versus is
c = [1, 2, 3, 4]
print(a == c)                    # Prediction: True
print(a is c)                    # Prediction: False
print(a is b)                    # Prediction: True

# 4. Immutable vs mutable
n = 1000
old_id = id(n)
n += 1
print(id(n) == old_id)           # Prediction: False
nums = [10]
old_id = id(nums)
nums += [11]
print(id(nums) == old_id)        # Prediction: True

# 5. Reference counting
data = []
start = sys.getrefcount(data)
alias = data
print(sys.getrefcount(data) - start)  # Prediction: 1
del alias
print(sys.getrefcount(data) - start)  # Prediction: 0


# 6. Garbage collector
class Node:
    other = None


gc.disable()                     # stop automatic collection for this demo
first, second = Node(), Node()
first.other, second.other = second, first
watcher = weakref.ref(first)     # watches without keeping it alive
del first, second
print(watcher() is not None)     # Prediction: True (the cycle keeps it)
gc.collect()
print(watcher() is None)         # Prediction: True (freed)
gc.enable()
