class SafeLock:
    def __setattr__(self, name, value):
        self.name = value

lock = SafeLock()

try:
    lock.status = "Locked"
    print("Variable Saved Successfully!")
except RecursionError:
    print("Caught a RecursionError!")