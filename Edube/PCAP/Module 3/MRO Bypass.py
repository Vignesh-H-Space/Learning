class Alpha:
    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        instance.log = ["AlphaNew"]
        return instance

    def __init__(self):
        self.log.append("AlphaInit")

class Beta(Alpha):
    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        instance.log.append("BetaNew")
        return instance

    def __init__(self):
        super().__init__()
        self.log.append("BetaInit")
