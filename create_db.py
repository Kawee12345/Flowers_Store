import sqlite3

# Connect to SQLite database (creates the file if it doesn't exist)
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# Create Categories table
cursor.execute('''
CREATE TABLE Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
''')

# Create Flowers table with Foreign Key
cursor.execute('''
CREATE TABLE Flowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category_id INTEGER,
    price REAL,
    description TEXT,
    stock INTEGER,
    FOREIGN KEY (category_id) REFERENCES Categories(id)
)
''')

# Insert mock data into Categories
categories = [
    ('Roses',),
    ('Tulips',),
    ('Lilies',),
    ('Orchids',)
]
cursor.executemany('INSERT INTO Categories (name) VALUES (?)', categories)

# Insert mock data into Flowers
flowers = [
    ('Red Rose', 1, 10.99, 'A beautiful red rose', 50),
    ('White Tulip', 2, 8.50, 'Elegant white tulip', 30),
    ('Pink Lily', 3, 12.00, 'Fragrant pink lily', 20),
    ('Purple Orchid', 4, 15.00, 'Exotic purple orchid', 15),
    ('Yellow Rose', 1, 11.50, 'Bright yellow rose', 40)
]
cursor.executemany('INSERT INTO Flowers (name, category_id, price, description, stock) VALUES (?, ?, ?, ?, ?)', flowers)

# Commit changes and close connection
conn.commit()
conn.close()

print("Database 'flowers_store.db' created successfully with tables and mock data!")