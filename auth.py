import bcrypt
import sqlite3
from database import connect_db, create_tables


def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())


def verify_password(password, hashed_password):
    return bcrypt.checkpw(password.encode(), hashed_password)


def register_user(username, password):
    username = username.strip()

    if not username or len(password) < 8:
        return False

    if len(password.encode()) > 72:
        return False    
    hashed_password = hash_password(password)
    conn = connect_db()

    try:
        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed_password.decode())
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def login_user(username, password):
    username = username.strip()

    if not username or len(password.encode()) > 72:
        return False    
    conn = connect_db()

    user = conn.execute(
        "SELECT password FROM users WHERE username = ?",
        (username,)
    ).fetchone()

    conn.close()
    if user is None:
        return False

    return verify_password(password, user[0].encode())    
if __name__ == "__main__":
    create_tables()

    print(register_user("", "Football123"))
    print(register_user("newuser", "123"))
    print(login_user("testuser", "Football123"))
    print(login_user("testuser", "WrongPassword"))
    print(login_user("unknownuser", "Football123"))