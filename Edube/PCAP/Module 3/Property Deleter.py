class Configuration:
    def __init__(self):
        self._mode = "PROD"

    @property
    def mode(self):
        return self._mode

    @mode.setter
    def mode(self, value):
        self._mode = value

    @mode.deleter
    def mode(self):
        self._mode = "DEFAULT"

cfg = Configuration()
cfg.mode = "DEV"

del cfg.mode
r1 = cfg.mode

del Configuration.mode

try:
    r2 = cfg.mode
except AttributeError:
    r2 = "Missing"

print(r1)
print(r2)
