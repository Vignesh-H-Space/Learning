class Transaction:
    def __init__(self, db):
        self.db = db
        self.snapshot = None

