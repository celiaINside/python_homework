# Task 1: Create a New SQLite Database
import sqlite3 

# Connect to the database
conn = None

try:
    with sqlite3.connect("../db/magazines.db") as conn:  # Create the file here, so that it is not pushed to GitHub!
        conn.execute("PRAGMA foreign_keys = 1")
        print("Database created and connected successfully.")
        cursor = conn.cursor()
# Task 2: Define Database Structure
# 1. The magazines table has a foreign key called publisher_id from the publishers table.
# The subscriptions table has two foreign keys: subscriber_id, which references the subscribers table, and magazine_id,
# which references the magazines table.

     # Create tables
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        )
        """)
    
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS magazines (
                magazine_id INTEGER PRIMARY KEY,
                mag_name TEXT NOT NULL UNIQUE,
                publisher_id INTEGER NOT NULL,
                FOREIGN KEY (publisher_id) REFERENCES publishers (publisher_id)
            )
            """)
    
        cursor.execute("""
                CREATE TABLE IF NOT EXISTS subscribers (
                    subscriber_id INTEGER PRIMARY KEY,
                    sub_name TEXT NOT NULL,
                    address TEXT NOT NULL
                )
                """)
    
        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS subscriptions (
                        subscriber_id INTEGER NOT NULL,
                        magazine_id INTEGER NOT NULL,
                        expiration_date TEXT NOT NULL,
                        PRIMARY KEY (subscriber_id, magazine_id),
                        FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id),
                        FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id)
                    )
                    """)
        print("Tables created successfully.")
    
except sqlite3.Error as e:
        print(f"An error occurred: {e}")
finally:
    if conn is not None:
        conn.close()

# Task 3: Populate Tables with Data
    
conn = sqlite3.connect("../db/magazines.db")
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()

def add_publisher (cursor, name):
    try:
        cursor.execute("INSERT INTO publishers (name) VALUES (?)", (name,))
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

def add_magazine (cursor, mag_name, publisher_id):
    try:
        cursor.execute("INSERT INTO magazines (mag_name, publisher_id) VALUES (?,?)", (mag_name, publisher_id,))
    except sqlite3.IntegrityError as e:
        print(f"Could not add magazine: {e}")

def add_subscriber (cursor, name, address):
    cursor.execute("SELECT * FROM subscribers WHERE sub_name = ? AND address = ?", (name, address,))
    results = cursor.fetchall()
    if len(results) > 0:
        print(f"{name} at {address} is already in the database.")
        return
    try:
        cursor.execute(
            "INSERT INTO subscribers (sub_name, address) VALUES (?, ?)",
            (name, address)
        )
    except sqlite3.IntegrityError as e:
        print(f"Could not add subscriber: {e}")

def add_subscription (cursor, subscriber_id, magazine_id, expiration_date):
    try:
        cursor.execute("INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date) VALUES (?,?,?)", (subscriber_id, magazine_id, expiration_date,))
    except sqlite3.IntegrityError as e:
            print(f"Could not add subscription: {e}")

conn.commit()
conn.close()