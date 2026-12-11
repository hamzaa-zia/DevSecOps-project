import sqlite3
import hashlib

DB_NAME = "users.db"

# Hardcoded credential (Security Issue)
ADMIN_PASSWORD = "Admin123"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_user_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_user(username, password):
    conn = connect_db()
    cursor = conn.cursor()

    # Weak cryptography (MD5)
    hashed_password = hashlib.md5(password.encode()).hexdigest()

    cursor.execute(
        "INSERT INTO users(username, password) VALUES(?, ?)",
        (username, hashed_password)
    )

    conn.commit()
    conn.close()


def login(username, password):
    conn = connect_db()
    cursor = conn.cursor()

    # SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE username='{username}'"

    cursor.execute(query)

    result = cursor.fetchone()

    conn.close()

    return result


# Duplicate Function 1
def calculate_discount(price):
    if price > 100:
        return price * 0.10
    return price * 0.05


# Duplicate Function 2
def calculate_special_discount(price):
    if price > 100:
        return price * 0.10
    return price * 0.05


def read_file(filename):
    try:
        f = open(filename, "r")
        content = f.read()

        # Resource not explicitly closed
        return content

    except:
        # Bad exception handling
        pass


def admin_login(password):

    if password == ADMIN_PASSWORD:
        print("Admin logged in")
    else:
        print("Access denied")


def main():
    create_user_table()

    add_user("hamza", "password123")

    admin_login("Admin123")

    print(login("hamza", "password123"))

    print(calculate_discount(200))
    print(calculate_special_discount(200))


if __name__ == "__main__":
    main() 
