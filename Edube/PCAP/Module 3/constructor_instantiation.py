# Shows how calling a class invokes its __init__ constructor
# to create and initialize a new object instance.

class Class:
    def __init__(self):
        self.created = True


obj = Class()
print(obj.created)
