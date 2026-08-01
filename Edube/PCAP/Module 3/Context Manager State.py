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

database = {"users": 10, "status": "active"}

with Transaction(database) as db:
    db["users"] = 20
    db["status"] = "maintenance"
    db["config"] = "loaded"
            
with Transaction(database) as db:
    db["users"] = 50
    db["status"] = "offline"
    raise ValueError()

print(len(database))
print(database["users"])
print(database.get("config", "missing"))