
import requests
import sqlite3

# Step 1: Connect to SQLite database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# Step 2: Create books table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL UNIQUE,
        author TEXT,
        publication_year INTEGER
    )
""")

print("Books table created successfully!")

# Step 3: Fetch book data from API
url = "https://openlibrary.org/search.json?q=python&limit=5"

response = requests.get(url, timeout=30)

if response.status_code == 200:

    data = response.json()
    books = data["docs"]

    # Step 4: Insert books into SQLite
    for book in books:

        title = book.get("title", "Unknown")
        authors = book.get("author_name", ["Unknown"])
        author = ", ".join(authors)
        year = book.get("first_publish_year")

        cursor.execute("""
            INSERT OR IGNORE INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
        """, (title, author, year))

        print("Title:", title)
        print("Author:", author)
        print("Publication Year:", year)
        print("-------------------------")

    # Save inserted records
    connection.commit()
    print("Books inserted successfully!")

    # Step 5: Retrieve books from SQLite
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()

    print("\nBooks stored in SQLite:")

    for row in rows:
        print(row)

else:
    print("Failed to fetch book data:", response.status_code)

# Step 6: Close database connection
connection.close()
