class Token:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        val = other.value if hasattr(other, 'value') else other
        return Token(self.value + val)
    
    def __radd__(self, other):
        val = other.value if hasattr(other, 'value') else other
        return Token(self.value + val + 100)