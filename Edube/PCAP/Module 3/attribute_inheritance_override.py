# Demonstrates how a subclass attribute overrides a parent class
# attribute when accessed from a further-derived subclass instance.

class A:
    v = 2


class B(A):
    v = 1


class C(B):
    pass


o = C()
print(o.v)
