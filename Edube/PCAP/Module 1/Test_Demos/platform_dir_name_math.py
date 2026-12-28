
import math
import platform

# Q1: platform.system() -> OS name (str), platform.version() -> OS version (str)
print("Q1 -> system()   :", platform.system())
print("Q1 -> version()  :", platform.version())
print("Q1 -> processor():", platform.processor())

# Q15: dir() returns a list of all entities available in a module
print("\nQ15 -> first 8 entities in math:", dir(math)[:8])

# Q16: __name__ stores the current module name ('__main__' when run directly)
print("\nQ16 -> __name__ when run directly:", __name__)

# Q18: math.e != math.pow(2, 4) -> True -> int(True) -> 1
result = math.e != math.pow(2, 4)
print("\nQ18 -> int(result):", int(result))
