"""math_and_dir_demo.py - dir() inspection and selected math module functions."""

import math

# 1. dir(module) lists all entities (functions, constants) inside a module
math_entities = [name for name in dir(math) if not name.startswith("__")]
print("Sample entities in math:", math_entities[:10], "...")

# 2. Rounding / truncation differences (classic PCAP exam topic!)
x, y = 1.4, -1.4
print("\nRounding 1.4 vs -1.4:")
print("ceil(1.4)  =", math.ceil(x), " | ceil(-1.4)  =", math.ceil(y))   # smallest int >= x
print("floor(1.4) =", math.floor(x), " | floor(-1.4) =", math.floor(y)) # largest int <= x
print("trunc(1.4) =", math.trunc(x), " | trunc(-1.4) =", math.trunc(y)) # drops decimal part (toward 0)

# 3. Other useful math functions
print("\nFactorial of 5:", math.factorial(5))           # 120
print("Hypotenuse (3, 4):", math.hypot(3, 4))         # 5.0
print("180 deg in radians:", math.radians(180))       # 3.14159... (pi)
print("sin(pi / 2):", math.sin(math.pi / 2))          # 1.0
