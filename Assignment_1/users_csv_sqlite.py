import csv
import sqlite3

# Step 1: Connect to SQLite database
connection = sqlite3.connect("users.db")
cursor = connection.cursor()

# Step 2: Create users table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
""")

print("Users table created successfully!")

# Step 3: Read CSV file
with open("Assignment_1/users.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
            INSERT OR IGNORE INTO users (name, email)
            VALUES (?, ?)
        """, (row["name"], row["email"]))

# Step 4: Save records
connection.commit()

# Step 5: Retrieve records
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

print("\nUsers stored in SQLite:")

for user in users:
    print(user)

# Step 6: Close connection
connection.close()

print("\nDatabase connection closed.")