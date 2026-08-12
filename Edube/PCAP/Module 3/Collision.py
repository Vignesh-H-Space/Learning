class SlotA:
    __slots__ = ['alpha']
    
    def __init__(self):
        self.alpha = 1

class SlotB:
    __slots__ = ['beta']
    
    def __init__(self):
        self.beta = 2

class SlotC(SlotA):
    __slots__ = ['gamma']

try:
    class SlotD(SlotA, SlotB):
        __slots__ = ['delta']
    res1 = "Success"
except TypeError:
    res1 = "TypeError"

obj = SlotC()
obj.alpha = 10
obj.gamma = 20

try:
    obj.beta = 30
    res2 = "Added"
except AttributeError:
    res2 = "AttributeError"

print(res1)
print(res2)
print(hasattr(obj, '__dict__'))


