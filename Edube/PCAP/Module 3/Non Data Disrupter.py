class ReadOnlyField:
    def __init__(self, value):
        self.value = value
        
    def __get__(self, instance, owner):
        if instance is None:
            return self
        return self.value
    
class Configuration:
    mode = ReadOnlyField("PROD")
    
    def __init__(self):
        self.mode = "DEV"
        self.debug = True