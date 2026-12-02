# Shows how double-underscore attributes undergo name mangling
# (raising AttributeError for a.__a) and can be reached via _A__a.

class A:
    def __init__(self, v):
        self.__a = v + 1


a = A(0)
try:
    print(a.__a)
except AttributeError as e:
    print("AttributeError:", e)

print(a._A__a)
