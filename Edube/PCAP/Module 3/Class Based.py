class AccessControl:
    def __init__(self, role):
        self.role = role
        self.calls = 0
    def __call__(self, fn):
        def wrapper(*args, **kwargs):
            self.calls += 1
            if self.role == "ADMIN":
                return fn(*args, **kwargs)
            raise PermissionError()
        return wrapper

@AccessControl("USER")
def delete_file(filename):
    return f"{filename} deleted"

@AccessControl("ADMIN")
def create_file(filename):
    return f"{filename} created"


try:
    print(create_file("data.txt"))
    print(delete_file("config.txt"))
except PermissionError:
    print("Action Blocked")

try:
    print(create_file.__class__.__name__)
    print(create_file.calls)
except AttributeError:
    print("Attribute Missing")
