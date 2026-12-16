"""main.py - imports and uses functions from module.py."""

from module import suml, prodl

zeroes = [0 for i in range(5)]  # [0, 0, 0, 0, 0]
ones = [1 for i in range(5)]    # [1, 1, 1, 1, 1]

print(suml(zeroes))  # Output: 0 (module.__counter becomes 1)
print(prodl(ones))   # Output: 1 (module.__counter becomes 2)
