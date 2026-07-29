class Sensor:
    def __init__(self):
        self._value = 0

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, val):
        self._value = val
        

class CalibratedSensor(Sensor):
    @property
    def value(self):
        return super().value + 10