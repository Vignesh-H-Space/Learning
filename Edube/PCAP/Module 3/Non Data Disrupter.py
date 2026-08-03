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
    
config = Configuration()

try:
    print(config.mode)
    Configuration.mode = "TEST"
    print(config.mode)
    config.mode = "LOCAL"
    print(config.mode)
except Exception as e:
    print(type(e).__name__)