class Sensor:
    def __init__(self):
        self._value = 0

    @property
    def value(self):
        return self._value