class Configuration:
    def __init__(self):
        self._mode = "PROD"

    @property
    def mode(self):
        return self._mode
