class VaultKey:
    def __init__(self, code):
        self.code = code

    def __hash__(self):
        return hash(self.code)

    def __eq__(self, other):
        if isinstance(other, VaultKey):
            return self.code == other.code
        return False
