import sqlite3


class UserDatabase:
    def __init__(self, db_path="directory.db"):
        self.db_path = db_path
        self._setup()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _setup(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    imported_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def bulk_insert_users(self, valid_records):
        inserted = 0
        with self._connect() as conn:
            cursor = conn.cursor()
            for name, email in valid_records:
                cursor.execute(
                    "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                    (name, email),
                )
                inserted += cursor.rowcount
            conn.commit()
        return inserted

    def list_users(self):
        with self._connect() as conn:
            return conn.execute("SELECT id, name, email FROM users ORDER BY id").fetchall()
