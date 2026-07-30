class DataStream:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        value = self.data[self.index]
        self.index += 1
        return value

stream = DataStream([10, 20, 30])

list_one = list(stream)
list_two = list(stream)

print(len(list_one))
print(len(list_two))
