class SystemState:
    def __init__(self):
        self.__secret = "Hidden Data"

        self.__config__ = "Public Data"

system = SystemState()

try:
    print(system.__config__)
    
    print(system.__secret)
except AttributeError:
    print("Caught an AttributeError!")