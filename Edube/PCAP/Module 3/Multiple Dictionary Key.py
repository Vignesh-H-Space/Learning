class VaultKey:
    def __init__(self, code):
        self.code = code

    def __hash__(self):
        return hash(self.code)

    def __eq__(self, other):
        if isinstance(other, VaultKey):
            return self.code == other.code
        return False

k1 = VaultKey("ALPHA")
k2 = VaultKey("BETA")

secure_storage = {
    k1: "Secret Data A",
    k2: "Secret Data B"
}

k1.code = "OMEGA"

print(len(secure_storage))

try:
    print(secure_storage[k1])
except KeyError:
    print("KeyError: k1")
    
try:
    print(secure_storage[VaultKey("ALPHA")])
except KeyError:
    print("KeyError: ALPHA")

