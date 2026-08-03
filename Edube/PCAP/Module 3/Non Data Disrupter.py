class ReadOnlyField:
    def __init__(self, value):
        self.value = value
        
    def __get__(self, instance, owner):
        if instance is None:
            return self
        return self.value