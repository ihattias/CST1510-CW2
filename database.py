import sqlite3


def connect_db():
    conn = sqlite3.connect("football.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():
    conn = connect_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS favourites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            player_name TEXT NOT NULL,
            club TEXT NOT NULL,
            notes TEXT,
            FOREIGN KEY (username) REFERENCES users(username)
        )
    """)

    conn.commit()
    conn.close()


def add_favourite(username, player_name, club, notes):
    conn = connect_db()
    conn.execute(
        "INSERT INTO favourites (username, player_name, club, notes) VALUES (?, ?, ?, ?)",
        (username, player_name, club, notes)
    )
    conn.commit()
    conn.close()


def get_favourites(username):
    conn = connect_db()
    favourites = conn.execute(
        "SELECT id, player_name, club, notes FROM favourites WHERE username = ?",
        (username,)
    ).fetchall()
    conn.close()
    return favourites


def update_favourite(username, favourite_id, notes):
    conn = connect_db()
    conn.execute(
        "UPDATE favourites SET notes = ? WHERE id = ? AND username = ?",
        (notes, favourite_id, username)
    )
    conn.commit()
    conn.close()


def delete_favourite(username, favourite_id):
    conn = connect_db()
    conn.execute(
        "DELETE FROM favourites WHERE id = ? AND username = ?",
        (favourite_id, username)
    )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_tables()
    print("Database created successfully")