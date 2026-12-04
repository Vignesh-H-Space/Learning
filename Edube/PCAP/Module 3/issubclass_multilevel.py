# Checks transitive inheritance across a multilevel class hierarchy
# using the built-in issubclass() function.

class A:
    pass


class B(A):
    pass


class C(B):
    pass


print(issubclass(C, A))
