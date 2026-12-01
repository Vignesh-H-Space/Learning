# Demonstrates how self.a() resolves methods in multiple inheritance
# based on the left-to-right order of base classes in C(B, A).

class A:
    def a(self):
        print('a')


class B:
    def a(self):
        print('b')


class C(B, A):
    def c(self):
        self.a()


o = C()
o.c()
