class Guardian:
    def __init__(self):
        self.shield = 100
        self.health = 50
    
    def __delattr__(self, name):
        if name == "shield":
            if getattr(self, name) > 0:
                self.__dict__[name] = 0
            else:
                super().__delattr__(name)
        else:
            super().__delattr__(name)

g = Guardian()

try:
    del g.shield
    shield_1 = getattr(g, 'shield', -1)
    
    del g.shield
    shield_2 = getattr(g, 'shield', -1)
    
    del g.health
    health_1 = getattr(g, 'health', -1)
    
    print(shield_1, shield_2, health_1)
except AttributeError:
    print("Caught an AttributeError")
