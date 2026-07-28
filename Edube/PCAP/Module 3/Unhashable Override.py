class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

p1 = Coordinate(1, 2)
p2 = Coordinate(1, 2)

try:
    my_set = {p1, p2}
    print(len(my_set))
except TypeError:
    print("Caught a TypeError!")