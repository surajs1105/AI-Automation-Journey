# Python 4: DatabaseConnection class with __enter__() and __exit__()
class DatabaseConnection:
    def __init__(self, name):
        self.name = name
        self.connected = False

    def __enter__(self):
        print(f"Connecting to database '{self.name}'...")
        self.connected = True
        print("Connection established")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"Disconnecting from database '{self.name}'...")
        self.connected = False
        if exc_type:
            print(f"An error occurred: {exc_type.__name__}: {exc_value}")
        print("Disconnected")
        return False                       # do not hide errors

    def query(self, sql):
        print("Running:", sql)


with DatabaseConnection("students_db") as db:
    db.query("SELECT * FROM students")
print("Connected after the block?", db.connected)

print("\n--- with an error inside ---")
try:
    with DatabaseConnection("students_db") as db:
        db.query("SELECT * FROM missing_table")
        raise RuntimeError("table not found")
except RuntimeError:
    print("Error handled outside; the connection was still closed:", not db.connected)
