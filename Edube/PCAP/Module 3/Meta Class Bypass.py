class Meta(type):
    _registry = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._registry:
            instance = super().__call__(*args, **kwargs)
            cls._registry[cls] = instance
            return instance
        cls._registry[cls].attempts += 1
        return cls._registry[cls]

class Service(metaclass=Meta):
    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        instance.created = True
        return instance

    def __init__(self, name):
        self.name = name
        self.attempts = 1
        
s1 = Service("Auth")
s2 = Service("Database")

print(s1 is s2)
print(s1.name)
print(s2.name)
print(s1.attempts)