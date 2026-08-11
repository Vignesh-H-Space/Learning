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

