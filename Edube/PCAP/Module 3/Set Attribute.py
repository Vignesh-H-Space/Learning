class SafeLock:
    def __setattr__(self, name, value):
        self.name = value

