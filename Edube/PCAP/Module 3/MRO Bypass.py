class Alpha:
    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        instance.log = ["AlphaNew"]
        return instance

    def __init__(self):
        self.log.append("AlphaInit")

