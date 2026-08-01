class Transaction:
    def __init__(self, db):
        self.db = db
        self.snapshot = None

    def __enter__(self):
        self.snapshot = self.db.copy()
        return self.db

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.db.clear()
            self.db.update(self.snapshot)
        return True
