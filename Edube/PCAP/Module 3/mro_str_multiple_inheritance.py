# Shows how Python's Method Resolution Order (MRO) selects __str__
# from the first parent class listed in multiple inheritance.

class A:
    def __str__(self):
        return 'a'


class B:
    def __str__(self):
        return 'b'


class C(A, B):
    pass


o = C()
print(o)
