class FaultySensor:
    def __init__(self):
        self.data = {"temp": 25}

    def __getattr__(self, name):
        if name == "pressure":
            raise ValueError("Hardware failure")
        return self.data[name]
    
sensor = FaultySensor()

try:
    r1 = hasattr(sensor, "temp")
except Exception as e:
    r1 = type(e).__name__