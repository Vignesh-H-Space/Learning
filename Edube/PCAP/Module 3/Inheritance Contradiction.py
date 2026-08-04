class DynamicParent:
    pass

class SlottedParent:
    __slots__ = ['alpha']

class HybridChild(DynamicParent):
    __slots__ = ['beta']

class StrictChild(SlottedParent):
    __slots__ = ['beta']
