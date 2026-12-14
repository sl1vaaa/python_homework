import sqlite3

def add_publisher(conn, name):
    cursor = conn.execute(
        "SELECT id FROM publishers WHERE name = ?",
        (name,)
    )

    result = cursor.fetchone()

    if result:
        print(f"Publisher '{name}' already exists.")
        return result[0]

    cursor = conn.execute(
        "INSERT INTO publishers (name) VALUES (?)",
        (name,)
    )

    print(f"Publisher '{name}' added.")
    return cursor.lastrowid


def add_magazine(conn, name, publisher_id):
    cursor = conn.execute(
        "SELECT id FROM magazines WHERE name = ?",
        (name,)
    )

    result = cursor.fetchone()

    if result:
        print(f"Magazine '{name}' already exists.")
        return result[0]

    cursor = conn.execute(
        "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",
        (name, publisher_id)
    )

    print(f"Magazine '{name}' added.")
    return cursor.lastrowid


def add_subscriber(conn, name, address):
    cursor = conn.execute(
        """SELECT id FROM subscribers
           WHERE name = ? AND address = ?""",
        (name, address)
    )

    result = cursor.fetchone()

    if result:
        print(f"Subscriber '{name}' already exists.")
        return result[0]

    cursor = conn.execute(
        "INSERT INTO subscribers (name, address) VALUES (?, ?)",
        (name, address)
    )

    print(f"Subscriber '{name}' added.")
    return cursor.lastrowid


def add_subscription(conn, subscriber_id, magazine_id, expiration_date):
    cursor = conn.execute(
        """SELECT id FROM subscriptions
           WHERE subscriber_id = ? AND magazine_id = ?""",
        (subscriber_id, magazine_id)
    )

    if cursor.fetchone():
        print("This subscription already exists.")
        return

    conn.execute(
        """INSERT INTO subscriptions
           (subscriber_id, magazine_id, expiration_date)
           VALUES (?, ?, ?)""",
        (subscriber_id, magazine_id, expiration_date)
    )

    print("Subscription added.")


conn = None

try:
    conn = sqlite3.connect("C:/Users/miros/CTD-repos/python_class/python_homework/db/magazines.db")

    conn.execute("PRAGMA foreign_keys = 1")

    # Task 2
    
    conn.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            id INTEGER PRIMARY KEY,
            name TEXT UNIQUE NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS magazines (
            id INTEGER PRIMARY KEY,
            name TEXT UNIQUE NOT NULL,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id) REFERENCES publishers(id)
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY,
            subscriber_id INTEGER NOT NULL,
            magazine_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id) REFERENCES subscribers(id),
            FOREIGN KEY (magazine_id) REFERENCES magazines(id),
            UNIQUE (subscriber_id, magazine_id)
        )
    """)

    print("All four tables created successfully!")

    # Task 3

    publisher1 = add_publisher(conn, "Penguin Random House")
    publisher2 = add_publisher(conn, "Condé Nast")
    publisher3 = add_publisher(conn, "Hearst")


    magazine1 = add_magazine(conn, "National Geographic", publisher2)
    magazine2 = add_magazine(conn, "Vogue", publisher2)
    magazine3 = add_magazine(conn, "Cosmopolitan", publisher3)


    subscriber1 = add_subscriber(
        conn, "John Smith", "123 Main Street"
    )

    subscriber2 = add_subscriber(
        conn, "Jane Doe", "456 Oak Avenue"
    )

    subscriber3 = add_subscriber(
        conn, "John Smith", "789 Pine Road"
    )

    add_subscription(conn, subscriber1, magazine1, "2027-12-31")
    add_subscription(conn, subscriber2, magazine2, "2027-06-30")
    add_subscription(conn, subscriber3, magazine3, "2027-09-15")


    conn.commit()

    print("\nDatabase populated successfully!")

    # Task 4

    print("\n--- All Subscribers ---")

    cursor = conn.execute(
        "SELECT * FROM subscribers"
    )

    for row in cursor:
        print(row)

    print("\n--- Magazines Sorted by Name ---")

    cursor = conn.execute(
        "SELECT * FROM magazines ORDER BY name"
    )

    for row in cursor:
        print(row)

    print("\n--- Magazines Published by Condé Nast ---")

    cursor = conn.execute("""
        SELECT magazines.name, publishers.name
        FROM magazines
        JOIN publishers
        ON magazines.publisher_id = publishers.id
        WHERE publishers.name = 'Condé Nast'
    """)

    for row in cursor:
        print(row)


except sqlite3.Error as error:
    if conn:
        conn.rollback()

    print(f"SQLite error: {error}")


finally:
    if conn:
        conn.close()
        print("\nDatabase connection closed.")
