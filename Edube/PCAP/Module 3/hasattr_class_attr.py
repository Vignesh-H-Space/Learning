# Uses hasattr() to check whether a class defines a specific
# class attribute by name and prints the boolean result.

class A:
    A = 1


print(hasattr(A, 'A'))
