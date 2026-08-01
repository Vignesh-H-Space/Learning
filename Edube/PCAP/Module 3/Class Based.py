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