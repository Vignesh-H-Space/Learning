# Demonstrates that passing unexpected arguments to __init__(self)
# raises a TypeError during object instantiation.

class A:
    def __init__(self):
        pass


try:
    a = A(1)
    print(hasattr(a, 'A'))
except TypeError as e:
    print("TypeError:", e)
