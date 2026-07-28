class MultiInit:
    def __init__(self):
        self.val = 1
    
    def __init__(self, val):
        self.val = val

try:
    obj1 = MultiInit()
    obj2 = MultiInit(5)
    print(obj2.val)
except TypeError:
    print("Caught a TypeError!")