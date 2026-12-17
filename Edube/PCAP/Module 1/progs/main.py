"""progs/main.py - importing a module from a sibling folder using sys.path."""

from sys import path

# Show the default search paths before modifying sys.path
print("Default sys.path:")
for p in path:
    print(" ", p)

# Add ..\modules (double backslash escapes '\' on Windows)
# Works when main.py is run from inside the 'progs' folder
path.append("..\\modules")

import module

zeroes = [0 for i in range(5)]
ones = [1 for i in range(5)]

print("\nResults from modules/module.py:")
print(module.suml(zeroes))
print(module.prodl(ones))
