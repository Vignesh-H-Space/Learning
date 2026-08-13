def init_func(self, val):
    self.val = val

def get_val(self):
    return self.val * 2

BaseDynamic = type('BaseDynamic', (), {'multiplier': 10})

DynamicChild = type('DynamicChild', (BaseDynamic,), {
    '__init__': init_func,
    'get_val': get_val
})

obj = DynamicChild(5)
r1 = obj.get_val()
r2 = obj.multiplier

try:
    DynamicChild.multiplier = 20
    r3 = obj.multiplier
    r4 = BaseDynamic.multiplier
    
except Exception:
    r3 = "Error"
    r4 = "Error"
    
print(r1)
print(r2)
print(r3)
print(r4)
