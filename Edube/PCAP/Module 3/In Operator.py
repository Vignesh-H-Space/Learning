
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

stream = NumberStream(5)

check_one = 8 in stream
check_two = 6 in stream
check_three = 10 in stream

try:
    check_four = next(stream)
except StopIteration:
    check_four = "Empty"

print(check_one)
print(check_two)
print(check_three)
print(check_four)
