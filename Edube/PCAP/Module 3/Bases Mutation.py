class SourceA:
    def fetch(self):
        return "Data A"

class SourceB:
    def fetch(self):
        return "Data B"
    
class DataStream(SourceA):
    def process(self):
        return f"Processed: {self.fetch()}"
    
stream = DataStream()
result_one = stream.process()

DataStream.__bases__ = (SourceB,)
result_two = stream.process()

try:
    DataStream.__bases__ = (SourceA, list)
    result_three = "Success"
except TypeError:
    result_three = "TypeError"
    
print(result_one)
print(result_two)
print(result_three)