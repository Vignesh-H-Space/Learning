class DataStream:
    def __init__(self):
        self.read = "Data Pending..."

    def read(self):
        return "Reading Data Stream..."

stream = DataStream()

try:
    print(stream.read())
except TypeError:
    print("Caught a TypeError! Strings are not callable.")