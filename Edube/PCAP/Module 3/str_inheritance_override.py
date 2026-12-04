# Shows how a subclass inherits __str__ from the nearest ancestor
# that defines it in a multilevel inheritance chain.

class A:
    def __str__(self):
        return 'a'


class B(A):
    def __str__(self):
        return 'b'


class C(B):
    pass


o = C()
print(o)
