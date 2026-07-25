from abc import abstractmethod

class Shape:
    @abstractmethod
    def area(self):
        pass

try:
    my_shape = Shape()
    print("Shape Created Successfully!")
except TypeError:
    print("Caught a TypeError! Cannot instantiate abstract class.")