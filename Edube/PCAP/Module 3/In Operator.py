
class NumberStream:
    def __init__(self, start):
        self.value = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.value > 10:
            raise StopIteration
        current = self.value
        self.value += 1
        return current
