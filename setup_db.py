import sqlite3

conn = sqlite3.connect("items.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
)
""")

# Insert sample data
cursor.execute("INSERT INTO items (name, price) VALUES (?, ?)", ("Apple", 5))
cursor.execute("INSERT INTO items (name, price) VALUES (?, ?)", ("Banana", 3))

conn.commit()
conn.close()
print("Database ready!")