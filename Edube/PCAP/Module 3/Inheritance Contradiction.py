class DynamicParent:
    pass

class SlottedParent:
    __slots__ = ['alpha']

class HybridChild(DynamicParent):
    __slots__ = ['beta']

class StrictChild(SlottedParent):
    __slots__ = ['beta']
    
obj1 = HybridChild()
obj2 = StrictChild()

obj1.alpha = 1
obj1.beta = 2
obj1.gamma = 3