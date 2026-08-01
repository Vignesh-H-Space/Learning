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
        
class Gamma(Beta):
    def __new__(cls, *args, **kwargs):
        return Alpha.__new__(cls)

    def __init__(self):
        self.log.append("GammaInit")
        super().__init__()


g = Gamma()

print(len(g.log))
print(g.log[0])
print(g.log[-1])