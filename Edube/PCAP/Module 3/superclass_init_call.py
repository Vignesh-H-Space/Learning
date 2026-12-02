# Shows how a subclass explicitly invokes its superclass constructor
# by passing self to A.__init__(self).

class A:
    def __init__(self):
        self.a = 1


class B(A):
    def __init__(self):
        A.__init__(self)
        self.b = 2


obj = B()
print(obj.a, obj.b)
